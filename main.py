from flask import Flask, render_template, request

app = Flask(_name_)

@app.route("/", methods=["GET", "POST"])
def main_page():
    user_name = None
    if request.method == "POST":
        user_name = request.form.get("user_name")
    
    return render_template('index.html', user_name=user_name)

if _name_ == "_main_":
    app.run(debug=True)