
from flask import Flask, render_template, request
import re

app = Flask(__name__)

def analyze_jd(jd):
    keywords = re.findall(r'\b[A-Za-z]{3,}\b', jd)
    return list(set([k.lower() for k in keywords]))[:20]

@app.route('/', methods=['GET','POST'])
def home():
    result = None
    if request.method == 'POST':
        jd = request.form.get('jd','')
        resume = request.form.get('resume','')
        keywords = analyze_jd(jd)
        matched = [k for k in keywords if k in resume.lower()]
        score = int((len(matched)/max(len(keywords),1))*100)
        result = {'keywords':keywords,'matched':matched,'score':score}
    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
