
import os

dataset_path = os.path.join(
    os.getcwd(),
    "dataset",
    "UCF101",
    "UCF-101"
)

print("Dataset path:", dataset_path)
print("Dataset exists:", os.path.exists(dataset_path))

if os.path.exists(dataset_path):

    classes = sorted([
        folder for folder in os.listdir(dataset_path)
        if os.path.isdir(os.path.join(dataset_path, folder))
    ])

    print("Total action classes:", len(classes))
    print("First 10 classes:", classes[:10])

    total_videos = 0

    for action in classes:
        action_path = os.path.join(dataset_path, action)

        videos = [
            f for f in os.listdir(action_path)
            if f.lower().endswith(".avi")
        ]

        total_videos += len(videos)

    print("Total videos:", total_videos)

else:
    print("Dataset not found! Check the folder location.")
