class Node:
    def __init__(self, question, answer):  #creating the node
        self.question = question
        self.answer = answer
        self.pointer = None

    def get_question(self):  #returns the question of the Node
        return self.question

    def get_answer(self):
        return self.answer

    def make_connection(self, Node):
        self.pointer = Node




