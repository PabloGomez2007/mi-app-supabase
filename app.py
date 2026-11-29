import os
from flask import Flask, render_template, request, redirect
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

url: str = os.environ.get("SUPABASE_URL")
key: str = os.environ.get("SUPABASE_KEY")
supabase: Client = create_client(url, key)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        nuevo_texto = request.form.get("texto")
        if nuevo_texto:
            supabase.table("mensajes").insert({"texto": nuevo_texto}).execute()
        return redirect("/")

    respuesta = supabase.table("mensajes").select("*").execute()
    return render_template("index.html", datos=respuesta.data)

if __name__ == "__main__":
    app.run(debug=True)
