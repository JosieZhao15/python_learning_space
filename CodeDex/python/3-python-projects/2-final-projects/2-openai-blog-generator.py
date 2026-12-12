"""
Task Instructions:

Step 1
create an API key at https://platform.openai.com/api-keys
save the API key

Step 2
install openai via terminal
python3 -m pip install openai

Step 3
import openai in .py code file

Step 4
define openai blog function using def openai_blog_generator():

Step 5
configure a loop that asks:
    - if user wants to write a blog
    - then ask what topic should be written

"""


import openai

openai.api_key = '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'

def openai_blog_generator(blog_topic):
    response = openai.chat.completions.create(
        # legacy was client.completions.create()
        # openai chat completions API https://developers.openai.com/api/reference/resources/chat/subresources/completions/methods/create/
        model = "gpt-6.1-terra",
        messages = [
            {
                "role": "user",
                "content": (f"Write a blog article about {blog_topic}")
                }
        ],
        max_completion_tokens = 250
    )
    retrieve_blog = response.choices[0].message.content
    return retrieve_blog

keep_writing = True
while keep_writing:
    # loop continues as long as keep_writing = True. 
    # it will keep asking the user to provide a blog article topic until user gives an input that is not Y
    user_input = input('Write a paragraph? Y for yes, anything else for no. ')
    if user_input == 'Y':
        blog_topic = input('What should this blog article talk about? ')
        print(openai_blog_generator(blog_topic))
    else:
        keep_writing = False
        print('No blog article is generated.')