import json
import pickle
import os.path
import pathlib

#Saving the list of topics
file_name = "data/my_data_file.json"
file = "data/data.pickle"
def save_data_list(all_topics): #savign data into the dictionary
    with open(file_name, "w") as f:
        f.write(json.dumps(all_topics))

#Loading the list of topics
def load_data_list():  #loading the data into the dictionary
    if not os.path.exists(file_name):
        return []
    with open(file_name, "r") as f:
        my_topics = json.loads(f.read())
    return my_topics

def save_data_dict(topics):
    with open(file, "wb") as f:
        pickle.dump(topics, f)

def load_data_dict():
    if not os.path.exists(file):
        return {}
    with open(file, "rb") as f:
        my_dict = pickle.load(f)
    return my_dict