#!/usr/bin/env python3

import readline

print("=" * 50)
print("SETUP NOTE: To use a custom profile picture, please")
print("place your image in a folder named 'img', name it")
print("'pfp-alt.jpg', and keep it next to this script, Once you add it, reload, and you will have the pfp all set!")
print("=" * 50)
print() # Just prints a blank line for spacing

name = input("What is your name: ")
title = input("What Is your title: ")
smol_disc = input("Descripbe yourself in one line: ")
big_disc = input("Describe yourself in detail: ")
skills_list = []

def skillask():
    skills_choice = input("Do you want to add skills? (Yes/No): ").strip().lower()
    if skills_choice in ["yes", "y"]:
        while True:
            skill = input("Enter a skill: ")
            skills_list.append(skill) # Save the skill to our list

            another = input("Do you have other skills? (Yes/No): ").strip().lower()
            if another not in ["yes", "y"]:
                break # This correctly breaks out of the while loop

skillask()

projects_list = []

def projectask():
    project_choice = input("Do you want to add projects? (Yes/No): ").strip().lower()

    if project_choice in ["yes", "y"]:
        while True:
            print("\n--- Adding New Project ---")
            p_title = input("Enter project title: ")
            p_desc = input("Enter project description: ")
            p_link = input("Enter project link/URL: ")

            # Save all three parts together as one item
            projects_list.append({
                "title": p_title,
                "description": p_desc,
                "link": p_link
            })

            another = input("Do you have other projects? (Yes/No): ").strip().lower()
            if another not in ["yes", "y"]:
                break

projectask()

socials_list = []
def socialask():
    social_choice = input("Do you want to add social links? (Yes/No): ").strip().lower()

    # A dictionary to map the user's input to your exact Font Awesome icon classes
    icon_mapping = {
        "github": "fab fa-github",
        "bluesky": "fab fa-bluesky",
        "telegram": "fab fa-telegram",
        "inbox": "fa-solid fa-inbox",
        "email": "fa-solid fa-inbox",
        "discord": "fa-brands fa-discord",
        "whatsapp": "fa-brands fa-whatsapp"
    }

    if social_choice in ["yes", "y"]:
        while True:
            print("\n--- Adding Social Link ---")
            print("Options: github, bluesky, telegram, email, discord, whatsapp")
            platform = input("Enter platform name: ").strip().lower()
            url = input("Enter your profile/contact URL: ").strip()

            # Find the icon class, default to a generic link icon if they type something else
            icon_class = icon_mapping.get(platform, "fa-solid fa-link")

            socials_list.append({
                "icon": icon_class,
                "url": url
            })

            another = input("Add another social link? (Yes/No): ").strip().lower()
            if another not in ["yes", "y"]:
                break
socialask()

html_skills = ""
for skill in skills_list:
    html_skills += f"    <span>{skill}</span>\n"

html_socials = ""
for soc in socials_list:
    html_socials += f'        <a href="{soc["url"]}" target="_blank"><i class="{soc["icon"]}"></i></a>\n'

html_projects = ""
for proj in projects_list:
    html_projects += f"""
    <div class="project-card">
      <div class="project-info">
        <h3>{proj['title']}</h3>
        <p>{proj['description']}</p>
        <a href="{proj['link']}" target="_blank">Visit &rarr;</a>
      </div>
      <iframe src="{proj['link']}" width="500" height="300"></iframe>
    </div>
    """

html_template = f"""<!DOCTYPE html>
<html>

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/7.0.1/css/all.min.css"
    integrity="sha512-2SwdPD6INVrV/lHTZbO2nodKhrnDdJK9/kg2XD1r9uGqPo1cUbujc+IYdlYdEErWNu69gVcYgdxlmVmzTWnetw=="
    crossorigin="anonymous" referrerpolicy="no-referrer" />
  <link rel="stylesheet" href="./style.css">
  <title>{name}</title>
</head>
<body>
   <div class="intro-container">
    <div class="intro">
     <h3> Hi I'm</h3>
      <h1>{name}</h1>
      <p>{smol_disc}</p>
      <div class="links">
      {html_socials}      </div>
      <h2>Title:</h2>
      <p>{title}</p>
    </div>
    <div class="intro-img">
      <img src="./img/pfp-alt.jpg" alt="pfp" width="350">
    </div>
  </div>
  <div class="about">
    <h2>About me</h2>
    <p>I'm {name}, {big_disc}.</p>
  </div>

  <h2>Skills</h2>
  <div class="skills">
{html_skills}  </div>

  <h1> My projects: </h1>
  <div class="projects">
{html_projects}  </div>

</body>
</html>
"""
with open("index.html", "w") as html_file:
    html_file.write(html_template)

css_template = """
@import url('https://fonts.googleapis.com/css2?family=Google+Sans+Code:ital,wght@0,300..800;1,300..800&display=swap');

:root {
  background-color: #282828;
}



body {
  font-family: "Google Sans Code", monospace;
  font-optical-sizing: auto;
  font-style: normal;
  background-color: #282828;
  color: #83a598;
  font-size: 18px;
  margin: 150px;
  text-decoration: none;
}

a {
  text-decoration: none;
  color: #8ec07c;
}


h1,
h2,
h3 {
  color: #fb4934;
  size: 30px;
}

.intro {
  font-style: bold;
}

.intro-img {
  align-self: center
}

.intro-img img {
  width: 250px;
  height: 250px;
  border-radius: 50%;
  object-fit: cover;
}

.intro-container {
  display: flex;
  align-items: center;
  justify-content: space-between;
  max-width: 1200px;
}

.projects {
  display: flex;
  flex-direction: column;
  gap: 40px;
}

.project-card {
  display: flex;
  flex-direction: row;
  justify-content: space-between;
  align-items: center;
  gap: 40px;
  border-bottom: 1px solid #4c566a;
  padding-bottom: 40px;
}

iframe {
    border-radius: 12px;
    border: 2px solid #3c3836;
    pointer-events: none;
    user-select: none;
}

.project-info {
  display: flex;
  flex-direction: column;
  gap: 10px;
  max-width: 400px;
}

.skills {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
}

.skills span {
  border: 1px solid #ebdbb2;
  color: #fbf1c7;
  padding: 4px 12px;
  font-size: 14px;
  background: none;
  border-radius: 0;
}

/* responsiveness shit */
@media (max-width: 768px) {
  body {
    margin: 20px;
  }

  .intro-container {
    flex-direction: column;
  }

  .intro-img img {
    width: 200px;
  }

  .project-card {
    flex-direction: column;

    iframe {
      width: 100%;
      height: 200px;
    }
  }
}
"""

with open("style.css", "w") as css_file:
    css_file.write(css_template)
