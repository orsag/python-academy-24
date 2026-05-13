

import re

import requests
from bs4 import BeautifulSoup


def extract_and_format_text_as_paragraphs():
    """
    This script fetches a webpage, finds a specific DIV, extracts its
    content, sanitizes it, and formats each child element's text as
    a separate paragraph.
    """
    # URL of the webpage to scrape
    url = 'https://stotranidhi.com/en/sri-dattatreya-stotram-in-english/'
    
    # Regex pattern to remove symbols that could break Markdown
    # This pattern excludes the pipe '|' symbol.
    markdown_breaking_symbols = r'[#\$%\^/\\\[\]*_~<>]'

    try:
        # Fetch the content from the URL
        response = requests.get(url)
        response.raise_for_status()

        # Parse the HTML content using BeautifulSoup
        soup = BeautifulSoup(response.text, 'html.parser')

        # Find the DIV element with the 'entry-content' class
        entry_content_div = soup.find('div', class_='entry-content')

        if entry_content_div:
            print("Found the 'entry-content' div. Processing and sanitizing content...")

            # Find all direct children of the entry-content div
            children = entry_content_div.find_all(recursive=False)
            
            divs_to_skip = 2
            extracted_text = []

            # Loop through children with ad-skipping and sanitization logic
            for child in children:
                # If a child contains the 'adsbygoogle' class, stop all processing
                if 'adsbygoogle' in child.get('class', []):
                    print("\nFound element with 'adsbygoogle' class. Stopping extraction.")
                    break

                # Skip the first two children that are divs
                if child.name == 'div' and divs_to_skip > 0:
                    divs_to_skip -= 1
                    print("Skipping an initial child div...")
                    continue
                
                # Extract text from the element
                text = child.get_text(strip=True, separator='\n')

                # Sanitize the extracted text using the regex pattern
                sanitized_text = re.sub(markdown_breaking_symbols, '', text)
                
                if sanitized_text:
                    extracted_text.append(sanitized_text)

            # Print the final extracted and sanitized text
            print("\n--- Final Sanitized Text (Formatted as Paragraphs) ---")
            if extracted_text:
                # MODIFICATION: Join the list of text blocks with two newlines
                # This creates a blank line between each block, forming paragraphs.
                final_output = "\n\n".join(extracted_text)
                print(final_output)
            else:
                print("No text was extracted after applying the rules.")

        else:
            print("Could not find a DIV with the class 'entry-content' on the page.")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching the URL: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == '__main__':
    extract_and_format_text_as_paragraphs()