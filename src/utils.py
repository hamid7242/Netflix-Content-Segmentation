import os



def create_directories():

    folders=[
        "models",
        "screenshots",
        "assets"
    ]


    for folder in folders:

        if not os.path.exists(folder):

            os.makedirs(folder)


    print(
        "Directories Ready"
    )