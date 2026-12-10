
from src.generator  import answer_question

# Test	Question
# English → English	What are the benefits of artificial intelligence in education?
# Arabic → Arabic	ما هي فوائد الذكاء الاصطناعي في التعليم؟
# Arabic → English	كيف يمكن للطاقة المتجددة تقليل انبعاثات الغازات الدفيئة؟
# English → Arabic	How can farmers conserve water?

def main():
    #response =answer_question("What are the benefits of artificial intelligence in education?")
    #response =answer_question("ما هي فوائد الذكاء الاصطناعي في التعليم")
    #response =answer_question("كيف يمكن للطاقة المتجددة تقليل انبعاثات الغازات الدفيئة")
    response =answer_question("How can farmers conserve water?")
    print(response) 

if __name__=="__main__":
    main()
