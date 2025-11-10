from Node import Node
from LinkedLIst import LinkedList
from topics import save_data_list
from topics import load_data_list
from topics import load_data_dict
from topics import save_data_dict
from answers import answers


data = load_data_list() # load the list with all the current topics
topics_dictionary = load_data_dict() #load the dictionary with key: Linked List


#function which lets the user write a topic name and ass flashcards
def topic():
    for sub in data:
        print(sub)
    user_topic = input("Enter a topic: ")
    if user_topic in topics_dictionary.keys(): #if the topic exist it returns the linked list linked to this topic
        return topics_dictionary[user_topic]  #returning a Linked List
    else:
        topics_dictionary[user_topic] = LinkedList(topic = user_topic)
        return topics_dictionary[user_topic]   #retuning a Linked List


#adds Nodes(flashcard) to the topic(Linked List)
def insert_flashcards():
    chosen_topic = topic()
    adding = True
    while adding:
        question = input("Enter a question for you flashcard: ")
        answer = input("Write the answer for the question: ")
        flashcard = Node(question, answer)  #creating a Node for the linked list
        chosen_topic.insert(flashcard)  #adding the Node to the linked list
        add = input("Do you want to more flashcards(True/False): ")
        if add.lower() == "false":
            adding = False
    data.append(chosen_topic.topic)
    save_data_list(data)
    save_data_dict(topics_dictionary)

def revision():
    print("Topics \n")
    for sub in data:   #showing all the topics to the user
        print(sub)
    rev_topic = input("Which topic you want to revise: ")
    if rev_topic in data:
        return topics_dictionary[rev_topic]    #returns a linked list
    else:
        print("This topic has not been created yet")
        return revision()

def learning():
    questions = revision()
    questions.traverse()
    order = {k : v for k, v in sorted(answers.items(), key = lambda v:v[1], reverse = True)}
    for ques in order:
        questions.insert(ques)

    do_again = input("Do you want to revise again(True/False):")
    if do_again:
        learning()
    elif do_again is False or do_again != False:
        print("Thanks for revising")
        exit()



# function to ask the user if they want to revise or make flashcards or end
def main():
    user_input = input("What do you want to do(r - revise, m - make flashcards, e - end): ")
    user_input.lower()
    if user_input == "r":
        learning()
    elif user_input == "m":
        insert_flashcards()
    elif user_input == "e":
        print("Thanks for revising")
        exit()
    else:
        main()

main()














