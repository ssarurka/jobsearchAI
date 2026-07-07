import requests
from bs4 import BeautifulSoup
import json

def get_section(headings, str_to_search):
    print("in get section")
    section_items = []
    for heading in headings:
        print(heading.get_text())
        if heading.get_text() == str_to_search:
            for section in heading.find_next_sibling():
                print(section.get_text)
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

def parse_greenhouse(url):
    job = {}
    response = requests.get(url).text
    soup = BeautifulSoup(response, "lxml")
    script = soup.find("script", string=lambda s: s and "window.__remixContext" in s)
    script_text = script.get_text()
    start_index = script_text.index("{")
    end_index = 0
    brace_count = 0
    for i in range(start_index, len(script_text)):
        if script_text[i] == "{":
            brace_count += 1
        elif script_text[i] == "}":
            brace_count -= 1
        if brace_count == 0:
            end_index = i + 1
            break
    #print(script_text[7300:7400])
    job_text = script_text[start_index:end_index]
    job_dict = json.loads(job_text)
    job["title"] = job_dict["state"]["loaderData"]["routes/$url_token_.jobs_.$job_post_id"]["jobPost"]["title"]
    job["location"] = job_dict["state"]["loaderData"]["routes/$url_token_.jobs_.$job_post_id"]["jobPost"]["job_post_location"]
    soup_description = BeautifulSoup(job_dict["state"]["loaderData"]["routes/$url_token_.jobs_.$job_post_id"]["jobPost"]["content"], "lxml")
    sections = soup_description.find_all("h4")
    print(sections)
    job["requirements"] = get_section(sections, "We’d love to hear from you if you have:")
    job["nice_to_have"] = get_section(sections, "While it’s not required, it’s an added plus if you also have:")
    return job

def write_to_file(url):
    response = requests.get(url)
    if response.status_code == 200:
        html = response.text
        try: 
            file = open("job.html", "w")
            file.write(html)
            if "Product Designer, AI Models" in html:
                print("Found the string. Outputted text in the file")
        except FileNotFoundError as e:
            print("error: ", e)
        finally: 
            file.close()
    else :
        print("URL not found", response.status_code)
    


#    job["title"] = soup.find("div", {"class": "job__title"}).find_next("h1").get_text()
  #  job["location"] = soup.find("div", {"class": "job__location"}).find_next("div").get_text()
 #   print(job["location"])

url = "https://job-boards.greenhouse.io/figma/jobs/5711913004?gh_jid=5711913004"

#ashby_job = parse_ashby(url)
#print(ashby_job)

