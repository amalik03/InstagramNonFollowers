from argparse import ArgumentParser
from nonfollowers import compute, load_json, validate_isJson
from pprint import pprint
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

    results = compute(following_data, followers_data)

    # Instagram is adding accounts that no longer exist into account for Following count
    # For a more accurate number, take the following number that is currently shown and subtract it with number of mutuals.
    print(f"Following Count: {results["following_count"]}")

    print(f"Follower Count: {results["followers_count"]}")

    print(f"Number of people that don't follow you back {results["not_following_back_count"]}")
    pprint(f"People that don't follow you back {results["not_following_back"]}")

    # print(f"Number of people that you don't follow that follow you {results["follower_but_not_following_count"]}")
    # pprint(f"People that don't you don't follow that follow you {results["follower_but_not_following"]}")

    # print(f"Number of Mutuals {results["mutuals_count"]}")
    # pprint(f"Mutuals {results["mutuals"]}")


if __name__ == "__main__":
    main()