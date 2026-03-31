from flask import Flask, render_template, request, send_file
import requests
from bs4 import BeautifulSoup
import csv
import os

app = Flask(__name__)

RESULTS_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results.csv')

@app.route('/', methods=['GET', 'POST'])
def index():
    message = ''
    message_type = 'success'
    show_download = False

    if request.method == 'POST':
        url = request.form['url'].strip()
        tag = request.form['tag'].strip()
        class_name = request.form['class_name'].strip()

        # Validate URL scheme
        if not url.startswith(('http://', 'https://')):
            message = "Invalid URL. Please include http:// or https://"
            message_type = 'error'
            return render_template('index.html', message=message, message_type=message_type, show_download=show_download)

        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, 'html.parser')

            # Extract elements
            if class_name:
                elements = soup.find_all(tag, class_=class_name)
            else:
                elements = soup.find_all(tag)

            if not elements:
                message = "No matching elements found."
            else:
                rows_written = 0
                with open(RESULTS_FILE, mode='w', newline='', encoding='utf-8') as file:
                    writer = csv.writer(file)
                    writer.writerow(['Extracted Text'])

                    for element in elements:
                        text = element.get_text(strip=True)
                        if text:
                            writer.writerow([text])
                            rows_written += 1

                if rows_written == 0:
                    message = "Elements were found but contained no text."
                else:
                    message = f"{rows_written} element(s) with text saved to results.csv."
                    show_download = True

        except requests.exceptions.Timeout:
            message = "The request timed out. Please check the URL and try again."
            message_type = 'error'
        except requests.exceptions.ConnectionError:
            message = "Could not connect to the URL. Please check the address."
            message_type = 'error'
        except requests.exceptions.HTTPError as e:
            message = f"HTTP error: {e}"
            message_type = 'error'
        except Exception as e:
            message = f"An error occurred: {e}"
            message_type = 'error'

    return render_template('index.html', message=message, message_type=message_type, show_download=show_download)

@app.route('/download')
def download():
    if not os.path.exists(RESULTS_FILE):
        return "No results file found. Please scrape a page first.", 404
    return send_file(RESULTS_FILE, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
