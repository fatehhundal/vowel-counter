from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def count_vowels():
    count = 0
    text = None
    
    if request.method == "POST" :
        text = request.form["text"]
        vowels = "aeiouAEIOU"
        for char in text:
            if char in vowels:
                count += 1
        
    return render_template("index.html", count=count, text=text)
    
if __name__ == "__main__":
    app.run(port=5000, debug=True)