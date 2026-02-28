import json
from pprint import pprint
from argparse import ArgumentParser, ArgumentTypeError
import os

# Take in a file path and check if it's a JSON file
# Returns the file path if it is a file with .json extension
def validate_isJson(file_path: str):
    file_name, file_ext = os.path.splitext(file_path)
    if file_ext != ".json":
        raise ArgumentTypeError("File must have a .json extension")
    return file_path

def load_json(file_path):
    try: 
        with open(file_path, 'r') as file: # Closes the file when its finished, including if an exception is raised
            return json.load(file)
    except FileNotFoundError:
        print(f"Error: File {file_path} does not exist")
        return None
    except json.JSONDecodeError:
        print(f"Error: Could not decode JSON from the file at {file_path}")
        return None
    
# Returning a list of instagram handles that user follows 
def extract_following(following_data) -> list:
    """
    following.json structure:
    {
      "relationship_following": [
        {
          "title": <username>,
          "string_list_data": [ { "href": "https://www.instagram.com/_u/<username>", "timestamp": <timestamp> } ]
        },
        ...
      ]
    }
    """

    all_following = []

    # Check if following_data is in correct format. Should be a dict, if not, return empty list
    if not isinstance(following_data, dict):
        print("Error: JSON is in not a dict at the top level. JSON structure is INVALID")
        return all_following
    
    # Check if the key, relationships_following, has a non empty list as its value.
    rel = following_data.get('relationships_following', [])

    # Check if relationships_following value is a list
    if not isinstance(rel, list):
        print("Error: relationship_following is not a list or is missing")
        return all_following
    
    # Iterate over the value of returned from .get(relationship_following)
    # Each element should be a dict
    for item in rel:
        # Don't process any value that is not a dict
        if not isinstance(item, dict):
            continue

        instagram_handle = item["title"]

        # If the value of title is empty, do not add it to the list
        if not instagram_handle:
            continue
        all_following.append(instagram_handle)

    return all_following


# Returning a list of instagram handles that follow user
def extract_followers(followers_data) -> list:
    """
    followers_1.json structure:
      [
        {
          "title": "",
          "media_list_data": [],
          "string_list_data": [
            { "href": <username>, "value": "https://www.instagram.com/<username>", "timestamp": <timestamp> }
          ]
        },
        ... 
      ]
    """
    all_followers = []

    # Check if the JSON data given to the fucntion is of type list. Return an empty list if it is not
    if not isinstance(followers_data, list):
        print("Error: JSON is not of type list at the top level. JSON structure is INVALID")
        return all_followers

    for item in followers_data:
        if not isinstance(item, dict):
            continue
        
        # Should return a list where the element is an dict --> [{ "href": ..., "value": ..., "timestamp": ... }]
        rel = item.get("string_list_data", [])

        # If the value returned from .get(string_list_data) is not empty AND
        # If the returned value is a list AND
        # If the only element in the list is of type dict, we're good to continue to process the JSON
        if rel and isinstance(rel, list) and isinstance(rel[0], dict):
            instagram_handle = rel[0]['value']
            if instagram_handle:
                all_followers.append(instagram_handle)
    return all_followers


# TODO: Work on developing a small webpage to list out all Instagram accounts and the links to them to easily unfollow
def main():
    # Create the ArgumentParser object
    parser = ArgumentParser()

    # Have it take in two files and validate that they're JSON files
    parser.add_argument("following_file", type=validate_isJson, help="List of following. Should be located in a file named following.json")
    parser.add_argument("followers_file", type=validate_isJson, help="List of followers. Should be located in a file named followers_1.json")

    # Retrieve the input at for each command
    args = parser.parse_args()

    # Take the files and process their data
    following_data = load_json(args.following_file)
    followers_data = load_json(args.followers_file)

    following = extract_following(following_data)
    followers = extract_followers(followers_data)

    following_set = set(following)
    followers_set = set(followers)
    not_following_back = following_set - followers_set

    follower_but_not_following = followers_set - following_set

    mutuals = following_set & followers_set

    # Instagram is adding accounts that no longer exist into account for Following count
    # For a more accurate number, take the following number that is currently shown and subtract it with number of mutuals.
    print(f"Following Count: {len(following)}")

    print(f"Follower Count: {len(followers)}")

    print(f"Number of people that don't follow you back {len(not_following_back)}")
    pprint(f"People that don't follow you back {not_following_back}")

    # print(f"Number of people that you don't follow that follow you {len(follower_but_not_following)}")
    # pprint(f"People that don't you don't follow that follow you {follower_but_not_following}")

    # print(f"Number of Mutuals {len(mutuals)}")
    # pprint(f"Mutuals {mutuals}")


if __name__ == "__main__":
    main()