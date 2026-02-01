from flask import Flask,render_template,request
from google import genai
import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(BASE_DIR, "model.pkl")

client = genai.Client(api_key="AIzaSyB7lxd53StIDiE77HY6Cszwi2zOfNVqvdo")

app = Flask(__name__)
@app.route('/',methods=["GET","POST"])
def index():
    if request.method == "GET":
        return render_template("index.html")
    elif request.method == "POST":
        v1=request.form.get("inp1")
        v2=int(request.form.get("inp2"))
        v3=int(request.form.get("inp3"))
        v4=request.form.get("inp4")
        v5=request.form.get("inp5")



        response = client.models.generate_content(
            model="gemini-3-flash-preview", contents=f"user want to plan a trip at{v1} and his budget."
        f"is{v2}he want to stay for{v3}fand his interest is{v4} and his choice travel type is{v5}generate{v3}days plan."
                                                 "fmandaterly give the output in html format"

        )
        result=response.text
        return render_template('result.html',res=result)



# app.run(debug=True)