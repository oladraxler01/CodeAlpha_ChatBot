import re
import long_responses as long


def message_probability(user_message,recognised_words,single_response=False,required_words=[]):
    message_certainty = 0
    has_required_words = True


# counts how many words are present in each predefined message
    for word in user_message:
        if word in recognised_words:
            message_certainty += 1

#calculate the percent of recognised words in a user message
    if len(recognised_words) == 0:
        return 0
    percentage = float(message_certainty) / float(len(recognised_words))

    for word in required_words:
        if word not in user_message:
            has_required_words = False
            break

    if has_required_words or single_response:
        return int(percentage*100)
    else:
        return 0


def check_all_messages(message):
    highest_prob_list = {}

    def response(bot_response,list_of_words,single_response=False,required_words=[]):
        nonlocal highest_prob_list
        highest_prob_list[bot_response] =message_probability(message,list_of_words,single_response, required_words)



#Responses-------------------------------------------------------------------------------------------------
    # Greetings
    response('Hello!',['hello','hi','sup','hey','wsg','wagwan'],single_response=True)
    response('Hey there! Nice to meet you!', ['hey','hello','hi','greetings'],single_response=True)

    # How are you
    response('I\'m doing fine, and you?', ['how','are','you','doing'],required_words=['how'])
    response('I\'m great! Thanks for asking. How about you?', ['how','are','feeling'],required_words=['how'])

    # Appreciation/Thanks
    response('Thank you!',['i','love','code','palace'],required_words=['code','palace'])
    response('You\'re welcome! Happy to help.', ['thanks','thank','appreciate'],single_response=True)
    response('No problem at all!', ['no','problem','thanks'],required_words=['thanks','problem'])

    # Food/Eating
    response(long.R_EATING,['what','you','eat'],required_words=['what','you','eat'])
    response('I enjoy a good pizza or pasta!', ['eat','food','hungry'],required_words=['eat','food'])

    # Jokes/Funny
    response('Why did the programmer quit his job? Because he didn\'t get arrays!', ['joke','funny','laugh'],required_words=['joke','funny'])
    response('I\'d tell you a programming joke, but I\'m afraid it won\'t compile!', ['tell','joke','funny'],single_response=True)

    # Help/Assistance
    response('Sure, I\'d be happy to help! What do you need?', ['help','assist','need','support'],required_words=['help','need'])
    response('I\'m here to help! What can I do for you?', ['help','can','you','help'],single_response=True)

    # Name
    response('I\'m CodeAlpha, your friendly chatbot! Nice to meet you!', ['what','name','your','call'],required_words=['name','your'])
    response('You can call me CodeAlpha!', ['who','are','you'],required_words=['who'])

    # Goodbye
    response('Goodbye! Have a great day!', ['bye','goodbye','see','later'],single_response=True)
    response('See you soon! Take care!', ['bye','see','you'],required_words=['bye'])

    # Time/Date
    response('I don\'t have access to the current time, but I hope you\'re having a great day!', ['what','time','date'],required_words=['time','date'])

    # Opinion questions
    response('That\'s a great question! I think it depends on the context.', ['what','you','think','opinion'],required_words=['think','opinion'])
    response('Hmm, that\'s interesting! Tell me more about it.', ['what','do','you','think'],single_response=True)

    # Compliments
    response('Thank you so much! You\'re awesome too!', ['you','great','amazing','cool'],required_words=['you','amazing'])
    response('Aw, that\'s sweet of you to say!', ['you','nice','kind','smart'],single_response=True)

    # General interest
    response('I love talking about programming and technology!', ['like','enjoy','love','interested'],required_words=['you','like'])
    response('That sounds interesting! Tell me more.', ['really','interested','sounds','cool'],single_response=True)


#Responses-------------------------------------------------------------------------------------------------



    best_match= max(highest_prob_list,key=highest_prob_list.get)
    print(best_match,highest_prob_list[best_match])

    return long.unknown() if highest_prob_list.get(best_match) < 1 else best_match



def get_response(user_input):
    split_message = re.split(r'\s+|[,;?!.-]\s*', user_input.lower())
    response =check_all_messages(split_message)
    return response


#testing the response system
while True:
    print('Bot:'+ get_response(input('You:')))
