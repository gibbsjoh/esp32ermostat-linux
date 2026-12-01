# new webserver in Flask - testing

from flask import Flask, request, jsonify

app = Flask(__name__)

# load html from file
file = open('index.html', 'r')
controlHTML = file.read()
file.close()

def addValuesToHTML(theHTML):
    # adds variable values to the control HTML page
    theHTML = theHTML.replace("a","b")
    return theHTML
    
# routes needed
# / - show control page
# /json - return JSON only
# /override/on - turn on 20 min heating blast
# /override/off - turn off 20 min heating blast
# /set - set temp eg /set/22
# to do - how to pass the json argument when calling from FM?
@app.route('/')
def rootRoute():
    controlHTMLWithValues = addValuesToHTML(controlHTML)
    return controlHTMLWithValues

@app.route('/json')
def json():
    theResponse = {}
    return theResponse

@app.route('/set',methods=['POST'])
def set():
    thePayload = request.json
    # parse the payload

# define functions for each endpoint
# def displayWebpage():
#     theHTML = "<html><head><title>ESP32ermostat</title><meta name=\"viewport\" content=\"width=device-width, initial-scale=1\"><link rel=\"icon\" href=\"data:,\"></head><body><H1>This is a test</H1>Testing</body></html>"
#     return theHTML

if __name__ == '__main__':
    app.run()