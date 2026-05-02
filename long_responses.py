import random


R_EATING = 'I\'m not sure if I\'m hungry, but I do love to eat code!'


def unknown():
    response = ["Could you please rephrase that? ",
                "...",
                "Sorry, I didn't get that. ",
                "What does that mean? "][random.randrange(4)]
    return response
