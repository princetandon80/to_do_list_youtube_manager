import json

FILE_NAME = "youtube.json"


def load_data():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_data(videos):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(videos, file, indent=4)


def list_all_vid(videos):
    print("\n" + "*" * 40)
    if not videos:
        print("No videos found.")
    else:
        for index, vid in enumerate(videos, start=1):
            print(f"{index}. {vid['name']}, Duration: {vid['time']}")
    print("*" * 40)


def add_video(videos):
    name = input("Enter name of the video: ").strip()
    time = input("Enter the time of the video: ").strip()
    videos.append({"name": name, "time": time})
    save_data(videos)
    print("Video added successfully.")


def update_video(videos):
    if not videos:
        print("No videos available to update.")
        return

    list_all_vid(videos)
    try:
        x = int(input("Enter the index of the video you want to update: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if 1 <= x <= len(videos):
        name = input("Enter the video name: ").strip()
        time = input("Enter the video time: ").strip()
        videos[x - 1] = {"name": name, "time": time}
        save_data(videos)
        print("Video updated successfully.")
    else:
        print("Invalid video selected.")


def delete_the_vid(videos):
    if not videos:
        print("No videos available to delete.")
        return

    list_all_vid(videos)
    try:
        x = int(input("Enter the video index that you want to delete: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    if 1 <= x <= len(videos):
        removed = videos.pop(x - 1)
        save_data(videos)
        print(f"Deleted: {removed['name']}")
    else:
        print("Invalid video selected.")


def main():
    videos = load_data()
    while True:
        print("\n" + "*" * 10 + " Youtube Manager " + "*" * 10)
        print("1. List all youtube videos")
        print("2. Add a youtube video")
        print("3. Update a youtube video details")
        print("4. Delete a youtube video")
        print("5. Exit the app")
        choice = input("Enter your choice: ").strip()

        if choice == "1":
            list_all_vid(videos)
        elif choice == "2":
            add_video(videos)
        elif choice == "3":
            update_video(videos)
        elif choice == "4":
            delete_the_vid(videos)
        elif choice == "5":
            break
        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()