from pathlib import Path

import spacy
from spacy import displacy


def test_1():
    # Tải mô hình ngôn ngữ
    nlp = spacy.load("en_core_web_sm")

    # Phân tích một câu bất kỳ
    doc = nlp("I would be grateful if you would send me further details.")

    html = displacy.render(doc, style="dep", page=True)

    # Ghi vào file cụ thể
    output_path = Path("syntax_tree.html")
    output_path.write_text(html, encoding="utf-8")

    print(
        "Đã xuất file thành công! Bạn hãy mở file 'syntax_tree.html' trong thư mục dự án để xem cây."
    )
    # Trực quan hóa cây cú pháp (Mở local server tại http://localhost:5000)
    # displacy.serve(doc, style="dep", auto_select_port=True)


def test_2():
    from nltk.tree import Tree
    import svgling

    # Chuỗi cấu trúc X-bar của câu
    xbar_str = "[TP [NP [N' [N I]]] [T' [T would] [VP [V' [V be] [AP [A' [A grateful]]]] [CP [C' [C if] [TP [NP [N' [N you]]] [T' [T would] [VP [V' [V send] [NP [N' [N me]]] [NP [N' [N further] [N details]]]]]]]]]]]"

    # Khởi tạo cây từ chuỗi
    tree = Tree.fromstring(xbar_str)

    # Vẽ cây thành đối tượng SVG
    svg_tree = svgling.draw_tree(tree)

    Path("image.svg").write_text(svg_tree, encoding="utf-8")
    # # Xuất trực tiếp ra file HTML (chứa mã SVG bên trong để double-click xem luôn)
    # with open("xbar_tree.html", "w", encoding="utf-8") as f:
    #     f.write(f"<html><body>{svg_tree._repr_svg_()}</body></html>")

    print("Đã xuất file xbar_tree.html thành công!")
