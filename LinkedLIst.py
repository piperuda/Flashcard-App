from answers import answers
class LinkedList:
    def __init__(self, topic):
        self.topic = topic
        self.head = None

    def get_topic(self):
        return self.topic

    def get_head(self):
        return self.head

    def insert(self, Node):
        if self.head is None:
            self.head = Node
        else:
            current_head = self.head
            while current_head is not None:
                if current_head.question == Node.question:
                    current_head = self.head
                    self.head = Node
                    self.head.make_connection(current_head)
                current_head = current_head.pointer


    def remove_head(self):  #removing the head of the linked list
        cur_head = self.head
        self.head = cur_head.pointer
        return cur_head

    # function which traverses through each Node
    def traverse(self):
        current_value = self.head
        while current_value is not None:
            print(f"The question is {str(current_value.question)}")
            user_answer = input("Enter an answer for this question: ")
            rem_question = self.remove_head()
            if user_answer == current_value.answer:
                answers[rem_question] = 1
            else:
                answers[rem_question] = 0
            current_value = self.head


