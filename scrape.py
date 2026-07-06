import requests
from bs4 import BeautifulSoup
import json

def get_section(headings, str_to_search):
    section_items = []
    for heading in headings:
        if heading.get_text() == str_to_search:
            for section in heading.find_next_sibling():
                section_items.append(section.get_text())
            return section_items

def parse_ashby(url):
    job = {}
    response = requests.get(url).text
    soup = BeautifulSoup(response, "lxml")
    important_scripts = soup.find("script", {"type": "application/ld+json"})
    job["title"] = soup.title.get_text()
    job_details = json.loads(important_scripts.get_text())
    job["location"] = job_details["jobLocation"]["address"]["addressLocality"] + ", " + job_details["jobLocation"]["address"]["addressRegion"]
    job["company"] = job_details['hiringOrganization']["name"]
    job["date_posted"] = job_details["datePosted"]
    job["employment_type"] = job_details["employmentType"]
    soup_description = BeautifulSoup(job_details["description"], 'lxml')
    sections = soup_description.find_all("h2")
    job["requirements"] = get_section(sections, "What You Need")
    job["nice_to_have"] = get_section(sections, "Nice-to-Haves")
    return job

url = "https://jobs.ashbyhq.com/ramp/e577622f-6657-4e53-8941-b3a774b04448"
ashby_job = parse_ashby(url)
print(ashby_job)






"""response2 = requests.get(url)
if response2.status_code == 200:
    html = response2.text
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
    print(f"Failed to retrive. Status code: {response.status_code}")"""