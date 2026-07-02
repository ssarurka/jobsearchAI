import requests

url = "https://www.dedaluslabs.ai/careers?ashby_jid=6037de96-d9c7-418f-ad23-56bb327225a6"
response = requests.get(url)
if response.status_code == 200:
    html = response.text
    try: 
        file = open("job.html", "w")
        file.write(html)
        if "Systems Engineer Summer 2027 Intern" in html:
            print("Found the string. Outputted text in the file")
    except FileNotFoundError as e:
        print("error: ", e)
    finally: 
        file.close()


else:
    print(f"Failed to retrive. Status code: {response.status_code}")