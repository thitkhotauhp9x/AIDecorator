import spacy
import benepar
from nltk.tree import Tree
import svgling
import sys


# 1. Khởi tạo mô hình spaCy và Benepar (chỉ chạy 1 lần)
def load_parser():
    print(
        "Đang tải mô hình ngôn ngữ và parser (quá trình này có thể mất một chút thời gian)..."
    )
    nlp = spacy.load(
        "en_core_web_md"
    )  # Dùng mô hình trung bình để cân bằng chính xác/tốc độ
    # Thêm 'benepar' vào pipeline của spaCy
    benepar.download("benepar_en3")
    nlp.add_pipe("benepar", config={"model": "benepar_en3"})
    return nlp


# 2. Phân tích câu và lấy chuỗi cấu trúc ngoặc (X-bar Bracket)
def get_parse_string(nlp, sentence):
    doc_chu_moi = parser(sentence.text)
    sent_moi = list(doc_chu_moi.sents)[0]
    return sent_moi._.parse_string
    # doc = nlp(sentence)
    # # Lấy câu đầu tiên và xuất chuỗi phân tích
    # sent = list(doc.sents)[0]
    # return sent._.parse_string


# 3. Xuất cây cú pháp ra file HTML/SVG
def export_tree_to_html(parse_string, output_filename="xbar_tree.html"):
    try:
        # Khởi tạo đối tượng cây NLTK từ chuỗi
        tree = Tree.fromstring(parse_string)

        # Dùng svgling để vẽ cây thành một đối tượng SVG
        svg_tree = svgling.draw_tree(tree)

        # Trích xuất mã nguồn SVG nguyên bản
        svg_code = svg_tree._repr_svg_()

        # Nhúng SVG vào một file HTML cơ bản để xem dễ dàng
        html_template = f"""
        <!DOCTYPE html>
        <html lang="vi">
        <head>
            <meta charset="UTF-8">
            <title>X-bar Tree Viewer</title>
            <style>
                body {{ font-family: sans-serif; display: flex; justify-content: center; align-items: center; min-height: 100vh; background-color: #f0f0f2; }}
                #tree-container {{ background-color: white; padding: 20px; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.1); max-width: 90%; overflow: auto; }}
                svg {{ max-width: 100%; height: auto; }}
            </style>
        </head>
        <body>
            <div id="tree-container">
                {svg_code}
            </div>
        </body>
        </html>
        """

        # Ghi file
        with open(output_filename, "w", encoding="utf-8") as f:
            f.write(html_template)

        print(f"[-] Đã tạo thành công file: {output_filename}")
        print(f"[-] Hãy mở file này bằng trình duyệt web của bạn.")

    except Exception as e:
        print(f"Lỗi khi xuất SVG: {e}")


# 4. Chạy chương trình chính
if __name__ == "__main__":
    # Nhập câu từ người dùng hoặc dùng câu mặc định
    if len(sys.argv) > 1:
        sentence_to_analyze = " ".join(sys.argv[1:])
    else:
        # Câu mặc định được trích xuất từ nội dung bạn đang xem
        sentence_to_analyze = (
            "I would be grateful if you would send me further details."
        )
        print(
            f"[-] Không tìm thấy tham số đầu vào. Sử dụng câu mặc định: '{sentence_to_analyze}'"
        )

    parser = load_parser()

    print("-" * 30)
    print(f"Đang phân tích câu: {sentence_to_analyze}")

    # Bước 1: Lấy cấu trúc cụm từ dạng ngoặc (Phân loại tự động)
    # Ví dụ: (S (NP (PRON I)) (VP (AUX would) (VP (AUX be) (ADJP (ADJ grateful))...)))
    raw_parse = get_parse_string(parser, sentence_to_analyze)

    print("-" * 30)
    print("Cấu trúc cụm từ thô (cần làm sạch để chuẩn X-bar):")
    print(raw_parse)

    # Bước 2: Chuyển đổi và xuất file
    export_tree_to_html(raw_parse, "output_xbar_tree.html")
    print("-" * 30)
