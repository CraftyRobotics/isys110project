import os
from datetime import datetime

#colorama docs: https://pypi.org/project/colorama/

#ALL HTML CODE BASED OFF OF W3 Schools Templates

# cool exception handling for 3rd party module if it is not installed on users computer
#learned from: https://labex.io/tutorials/python-how-to-handle-modulenotfounderror-in-python-417559
try:
    from colorama import init as colorama_init, Fore, Style
    colorama_init(autoreset=True)
    #uses HAS_COLORAMA variable to nullify the usage if it is not installed since it isnt neccisary
    HAS_COLORAMA = True
except ImportError:
    # If colorama is not installed the program will still work
    HAS_COLORAMA = False
    print("Colorama is not installed")

#sets premade folder names
PAGES_FOLDER = "pages"
IMAGES_FOLDER = "images"

#success function (using colorama) prints in fancy green text
def print_success(message):
    if HAS_COLORAMA:
        print(f"{Fore.GREEN}{message}{Style.RESET_ALL}")
    else:
        print(message)

#error function prints in red using colorama
def print_error(message):
    if HAS_COLORAMA:
        print(f"{Fore.RED}{message}{Style.RESET_ALL}")
    else:
        print(message)


def create_folders():

    #create pages folder if it doesnt exist
    if not os.path.exists(PAGES_FOLDER):
        os.makedirs(PAGES_FOLDER)

#function to add html to the name of the file
def clean_filename(filename):
        filename = filename + ".html"
        return filename

# My code that did not work because there was a logic error (I didnt know what to do).  
# 
# function to get the file names of uploaded image files
#source: 
#https://www.geeksforgeeks.org/python/python-list-files-in-a-directory/
#def get_images():
#    dir_path = "Images"
#    images = []
#    for image in os.listdir(dir_path):
#        complete = os.path.join(dir_path, image)
#        if os.path.isfile(complete):
#            images.append(image)
#            #MAKE THE DEF RETURN THE LIST
#
#    for i in images:
#        image1 = images[-1]
#        image2 = images[-2]
#        image3 = images[-3]
#        image4 = images[-4]
#
#        return image1, image2, image3, image4
# ----------- This is AI generated code from [ChatGPT] ----------

def get_image_files():
    """Find all image files in the images folder."""
    if not os.path.exists(IMAGES_FOLDER):
        return []
    
    image_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.svg', '.webp']
    images = []
    
    for filename in os.listdir(IMAGES_FOLDER):
        # Check if file has an image extension
        ext = os.path.splitext(filename)[1].lower()
        if ext in image_extensions:
            images.append(filename)
    
    return sorted(images)

# ----------- End of AI generated code --------------------------------------



#simple function to recieve user input
def get_user_input(prompt):
        user_input = input(f"{prompt}".strip())
        return user_input

#function to make the headerpage with users inputs
def create_header(site_title, pages_dict):
    #based on W3schools CSS Templates flexbox layout
    header = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{site_title}</title>
  <link rel="stylesheet" href="../styles.css">
</head>
<body>

<header>
  <h1>{site_title}</h1>
</header>

<nav>
  <a href="../index.html">Home</a>"""
    
# My code that did not work because there was a logic error.  
#     if pages_dict:
#    for filename in pages_dict:
#        header += '\n  <a href="{}">{}</a>'.format(filename)
#
#    header += "\n</nav>\n\n"
#    return header
# ----------- This is AI generated code from [ChatGPT] ----------
 # Add links to all pages
    if pages_dict:
        sorted_pages = sorted(pages_dict.items(), key=lambda x: x[1])
        for filename, label in sorted_pages:
            header += f'\n  <a href="{filename}">{label}</a>'
    
    header += "\n</nav>\n\n"
    return header
# ----------- End of AI generated code --------------------------------------
#Using lambda to sort and create short functions was also used later in the code when pages_dict was recalled

   

#fuunction to create footer
#Is a footer neccisary for a simple site like this?
def create_footer():
    footer = """
<footer>
  <p>Made by Casper with python3</p>
  <p>HTML and CSS styling based from w3schools templates</p>
</footer>

</body>
</html>
"""
    return footer

#function to show images that are in the images folder
def show_available_images():
    images = get_image_files()
    print("\nAvailable images in 'images' folder:")
    for i, img in enumerate(images, 1):
        print(f"{i}. {img}")
    return images

#function to get input from user fot main body of website
#source for trick on how to end input with a terminator: 
#https://www.learnbyexample.org/taking-multiline-input-from-a-user-in-python/
def get_page_content(page_label):
    print(f"\n--- Enter content for: {page_label} ---")
    images = show_available_images()
    print("\nTo use an image, type:")
    print("  {{image1}} or {{image2}} etc. to insert the corresponding image")
    
    print("\nType 'DONE' on a new line when finished.\n")
    
    content_lines = []
    
    while True:
        line = input()
        
        if line.strip().upper() == "DONE":
            break
        
        #make image placeholders actual image tags
        for i, img in enumerate(images, 1):
            placeholder = f"{{{{image{i}}}}}"
            if placeholder in line:
                img_tag = f'<img src="../{IMAGES_FOLDER}/{img}" alt="{img}" style="max-width: 600px;">'
                line = line.replace(placeholder, img_tag)
        content_lines.append(line + "<br>")
    
    return "\n".join(content_lines)

#Function to add all the other function outputs together to make a page file
def create_page_file(filename, page_label, header, footer, content):
    page_path = os.path.join(PAGES_FOLDER, filename)
    
    full_html = header
    full_html += f"<main>\n  <h2>{page_label}</h2>\n  "
    full_html += content
    full_html += "\n</main>\n"
    full_html += footer
    
    with open(page_path, 'w') as f:
        f.write(full_html)
    
    print(f"Created: {filename}")


def create_homepage(site_title, pages_dict):
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{site_title}</title>
  <link rel="stylesheet" href="styles.css">
</head>
<body>

<header>
  <h1>{site_title}</h1>
</header>

<nav>
  <a href="index.html">Home</a>"""
    

    if pages_dict:
        sorted_pages = sorted(pages_dict.items(), key=lambda x: x[1])
        for filename in sorted_pages:
            html += f'\n  <a href="pages/{filename}"</a>'
    
    html += "\n</nav>\n\n<main>\n"
    
    #add all images from the images folder
    images = get_image_files()
    if images:
        html += "  <div>\n"
        for img in images:
            html += f'    <img src="{IMAGES_FOLDER}/{img}" alt="{img}">\n'
        html += "  </div>\n\n"
    
    html += f"  <h2>Welcome</h2>\n"
    html += f"  <p>Welcome to {site_title}!</p>\n"
    
    #add page links if there are any pages
    if pages_dict:
        html += "\n  <h3>Pages</h3>\n  <ul>\n"
        sorted_pages = sorted(pages_dict.items(), key=lambda x: x[1])
        for filename, label in sorted_pages:
            html += f'    <li><a href="pages/{filename}">{label}</a></li>\n'
        html += "  </ul>\n"
    
    html += """</main>

<footer>
  <p>Website created with simple_web_creator.py</p>
</footer>

</body>
</html>
"""
    
    with open("index.html", 'w') as f:
        f.write(html)
    
    print("Created homepage: index.html")


def create_stylesheet():
    # Based on W3Schools CSS Templates (https://www.w3schools.com/css/css_templates.asp)
    # Using a simplified flexbox layout style
    css = """
* {
  box-sizing: border-box;
}

body {
  font-family: Arial, Helvetica, sans-serif;
  margin: 0;
  padding: 0;
}

/* Header */
header {
  background-color: #666;
  padding: 30px;
  text-align: center;
  font-size: 35px;
  color: white;
}

header h1 {
  margin: 0;
}

/* Navigation Bar */
nav {
  display: flex;
  background-color: #333;
  padding: 14px;
}

nav a {
  color: white;
  padding: 14px 20px;
  text-decoration: none;
  text-align: center;
}

nav a:hover {
  background-color: #ddd;
  color: black;
}

/* Main Content Area */
main {
  padding: 20px;
  background: #f1f1f1;
  min-height: 300px;
}

main h2 {
  margin-top: 0;
}

/* Images */
img {
  max-width: 100%;
  height: auto;
  display: block;
  margin: 10px 0;
}

/* Footer */
footer {
  background-color: #777;
  padding: 10px;
  text-align: center;
  color: white;
}

/* Responsive layout - makes navigation stack on small screens */
@media screen and (max-width: 600px) {
  nav {
    flex-direction: column;
  }
  
  nav a {
    padding: 10px;
  }
}
"""
    
    with open("styles.css", 'w') as f:
        f.write(css)
#Function to kickoff user interaction (site title)
def get_site_title():
    print("\n--- Website Setup ---")
    while True:
        title = input("Enter your website title: ").strip()
        #simple error handling to prevent empty name
        if title:
            print(f"Site title set to: {title}")
            return title
        else:
            print("Title cannot be empty. Please try again.")


def setup_pages():
    pages_dict = {}
    print("\n--- Set Up Your Pages ---")
    while True:
        page_name = input("Enter page name or press Enter to finish: ").strip()
        if not page_name:
            break
        
        filename = clean_filename(page_name)
        pages_dict[filename] = page_name
        print(f"Page added: {page_name}\n") 
    return pages_dict


#Main function to compile the site
def main():
    print_success("CASPERS WEBSITE CREATOR")
    
    create_folders()
    
    site_title = get_site_title()

    pages_dict = setup_pages()
    
    header = create_header(site_title, pages_dict)

    footer = create_footer()
    
    if pages_dict:
        print("\n--- Creating pages ---")
        print("Enter content for the body of your page\n")
        #For loop using same lamda logic learned from AI fix above (adapted)
    for filename, label in sorted(pages_dict.items(), key=lambda x: x[1]):
        content = get_page_content(label)
        create_page_file(filename, label, header, footer, content)

    create_homepage(site_title, pages_dict)
    create_stylesheet()

    print_success("\nWEBSITE CREATED SUCCESSFULLY!")
    print("Open 'index.html' in a browser to view your super cool site")

main()