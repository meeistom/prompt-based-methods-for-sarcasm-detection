from json import load, dump
from os import makedirs

### DATA STUFF ###

def load_json(file_path: str)-> dict:
    '''Function to load a JSON file.
    
    Args:
        file_path (str): Path to the JSON file location.

    Returns:
        dct: Dictionary parsing of the JSON file.
    '''

    with open(file_path, 'r') as f:
        return load(f)
    
def save_json(file_path: str, data: dict):
    '''Function to save a dictionary as a JSON file.
    
    Args:
        file_path (str): Path to save the JSON file at.
        data (dict): The dictionary to save.
    '''

    path = file_path.split('/')
    
    if len(path) != 1:

        folder_path = '/'.join(path[:-1])

        try:
            makedirs(folder_path)
        except FileExistsError:
            pass

    with open(file_path, 'w') as f:
        dump(data, f, indent=4)

def save_jsonl(file_path: str, data: dict):
    '''Function to save a dictionary as a JSONL file.
    
    Args:
        file_path (str): Path to save the JSONL file at.
        data (dict): The dictionary to save.
    '''

    path = file_path.split('/')
    
    if len(path) != 1:

        folder_path = '/'.join(path[:-1])

        try:
            makedirs(folder_path)
        except FileExistsError:
            pass

    with open(file_path, 'w') as f:
        for obj in data:
            dump(obj, f)
            f.write('\n')

### MODEL STUFF ###

# Response Generation
def model_response(client, model_name: str, content: str)-> str:
    '''Function to save a dictionary as a JSON file.
    
    Args:
        client (client): An AI client.
        model_name (str): The name of the model.
        content (str): The prompt to be given to the model.

    Returns:
        str: The response as a string.
    '''

    chat_response = client.chat.complete(
        model = model_name,
        messages = [
            {
                'role': 'user',
                'content': content,
            },
        ]
    )

    return chat_response.choices[0].message.content.strip()

if __name__ == '__main__':
    # data = load_json('demo_code/test.json')
    # print(data)
    # save_json('demo_code/save.json', data)
    # save_jsonl('demo_code/save.jsonl', [data])


    pass