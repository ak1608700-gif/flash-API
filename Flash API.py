from flask import flask
app = flask(__name__)
@app.rout("/")
def home():
    return"""
    <h1> i am home page</h1>
    <h2> i am using flask framework</h2>
    """
@app.route("/about")
def aboute():
    return"""
    <h1> i am about page</h1>
    <h2> i am running in flask</h2>
    """
if __name__=='__main__':
    app.run(deburg=True)
