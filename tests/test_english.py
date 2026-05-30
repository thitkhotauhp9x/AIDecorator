from langchain_core.messages import HumanMessage, SystemMessage
from rich.console import Console
from rich.markdown import Markdown

from ai_decorator.fs import FS
from ai_decorator.main import r


@r
def translate(text: FS):
    yield HumanMessage(f"""Translate the following content into Vietnamese:
{text:xml/content}
""")


@r
def phanbiet(first_word, second_word):
    yield SystemMessage("""Instruction: How to Distinguish Between Two English Words                       

Step 1: Choose Two Words                                                        

 • Select the two English words you wish to compare. For example, let’s use     
   "affect" and "effect."                                                       

Step 2: Identify the Parts of Speech                                            

 1 Affect:                                                                      
    • Part of Speech: Verb                                                      
    • Example: "The weather can affect your mood."                              
 2 Effect:                                                                      
    • Part of Speech: Noun                                                      
    • Example: "The effect of the new law was immediate."                       

Step 3: Determine the Meaning                                                   

 1 Affect:                                                                      
    • Meaning: To influence or make a change in something.                      
 2 Effect:                                                                      
    • Meaning: A change that has occurred as a result of an action or cause.    

Step 4: Explore the Origins                                                     

 1 Affect:                                                                      
    • Origin: From Middle English, derived from Latin "afficere," which means   
      "to do something to, to influence."                                       
 2 Effect:                                                                      
    • Origin: From Middle English, derived from Latin "effectus," which means   
      "accomplishment, performance."                                            

Step 5: Note Usage in Sentences                                                 

 • Construct sentences to illustrate the correct usage of each word:            
    • Affect: "The new policy will greatly affect how we operate."              
    • Effect: "The effect of the policy was a significant improvement in        
      productivity."                                                            

Step 6: Recognize Common Confusions                                             

 • Many people confuse "affect" and "effect" because they sound similar and are 
   related in concept. Remember, "affect" (verb) is about action, while "effect"
   (noun) refers to a result.                                                   

Step 7: Use Mnemonics for Recall                                                

 • To help recall which is which:                                               
    • Remember Affect (Action) starts with "A" for "Action."                    
    • Remember Effect (End result) starts with "E" for "End."                   

Conclusion:                                                                     

 • By going through these steps – identifying parts of speech, determining      
   meanings, exploring origins, noting usage, and recognizing common confusions 
   – you can effectively distinguish between any two English words.             

Additional Tips:                                                                

 • Practice: Regularly practice by choosing different pairs of words to compare 
   using the same steps.                                                        
 • Resources: Utilize dictionaries, thesauruses, and online resources to deepen 
   your understanding of word differences.
""")
    yield HumanMessage(f"""Phân biệt hai từ sau:
{first_word:xml/firstWord}
{second_word:xml/secondWord}
""")


def test_english():
    # vi = translate(FS("all the preparations"))
    # print(vi.content)
    result = phanbiet(FS("fell"), FS("felt"))
    console = Console(force_terminal=True)
    console.print(Markdown(result.content))
