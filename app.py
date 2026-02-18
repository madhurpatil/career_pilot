from flask import Flask, render_template, request, redirect, url_for
from flask_login import login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from werkzeug.utils import secure_filename
from models.analysis import Analysis
from extensions import db
import os

# ---------- CREATE APP FIRST ----------
app = Flask(__name__)

app.config['SECRET_KEY'] = 'careerpilotsecret'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

UPLOAD_FOLDER = os.path.join('static', 'uploads')
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


# ---------- IMPORT EXTENSIONS ----------
from extensions import db, login_manager

# ---------- INITIALIZE EXTENSIONS ----------
db.init_app(app)
login_manager.init_app(app)
login_manager.login_view = "login"

# ---------- IMPORT MODELS AFTER DB INIT ----------
from models.user import User
from models.analysis import Analysis

# ---------- IMPORT AI MODULES ----------
from ai.resume_parser import extract_resume_text
from ai.semantic_engine import semantic_score
from ai.skill_engine import detect_skills, detect_gaps
from ai.salary_predictor import estimate_salary
from ai.job_scraper import fetch_jobs
from ai.report_generator import generate_full_report

# ---------- CREATE UPLOAD FOLDER ----------
os.makedirs("uploads", exist_ok=True)


# ---------- LOGIN MANAGER ----------
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# ---------- ROUTES ----------

@app.route("/")
def home():
    if current_user.is_authenticated:
        return redirect("/dashboard")
    return render_template("index.html")



@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]
        name = request.form["name"]
        branch = request.form["branch"]
        year = request.form["year"]

        # 🔍 Check if username already exists
        existing_user = User.query.filter_by(username=username).first()
        if existing_user:
            return render_template(
                "register.html",
                error="Username already exists. Try another one."
            )

        # 🔍 Check if email already exists
        existing_email = User.query.filter_by(email=email).first()
        if existing_email:
            return render_template(
                "register.html",
                error="Email already registered. Please login."
            )

        hashed_password = generate_password_hash(password)

        new_user = User(
            username=username,
            email=email,
            password=hashed_password,
            name=name,
            branch=branch,
            year=year,
            profile_pic="default.png"
        )

        db.session.add(new_user)
        db.session.commit()

        return redirect("/login")

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = User.query.filter_by(username=username).first()

        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for("dashboard"))
        
        return "Invalid credentials"

    return render_template("login.html")


@app.route("/dashboard")
@login_required
def dashboard():
    analyses = Analysis.query.filter_by(user_id=current_user.id).all()

    total_analyses = len(analyses)

    if total_analyses > 0:
        avg_score = round(sum(a.score for a in analyses) / total_analyses, 2)
    else:
        avg_score = 0

    return render_template(
        "dashboard.html",
        analyses=analyses,
        total_analyses=total_analyses,
        avg_score=avg_score
    )


@app.route("/profile", methods=["GET", "POST"])
@login_required
def profile():

    if request.method == "POST":

        file = request.files.get("profile_pic")

        if file and file.filename != "":
            filename = secure_filename(file.filename)

            save_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
            file.save(save_path)

            # Save filename to DB
            current_user.profile_pic = filename
            db.session.commit()

            return redirect(url_for("profile"))  # 🔁 Refresh page

    total_analyses = Analysis.query.filter_by(user_id=current_user.id).count()

    return render_template(
        "profile.html",
        total_analyses=total_analyses
    )



@app.route("/analyze", methods=["POST"])
@login_required
def analyze():

    # ---------------- GET INPUT ----------------
    file = request.files.get("resume")
    job_text = request.form.get("job")

    if not file or file.filename == "":
        return redirect("/dashboard")

    # ---------------- SAVE FILE SAFELY ----------------
    from werkzeug.utils import secure_filename

    filename = secure_filename(file.filename)
    filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
    file.save(filepath)

    # ---------------- EXTRACT TEXT ----------------
    resume_text = extract_resume_text(filepath)

    # ---------------- AI INTELLIGENCE PIPELINE ----------------

    # 1️⃣ Semantic Probabilistic Scoring
    semantic_data = semantic_score(resume_text, job_text)

    # 2️⃣ Skill Detection
    skills = detect_skills(resume_text)

    # 3️⃣ Context-aware Gap Detection
    gaps = detect_gaps(skills, job_text)

    # 4️⃣ Salary Prediction (ML-style)
    salary_data = estimate_salary(
        skill_count=len(skills),
        semantic_score=semantic_data["overall_probability"]
    )

    # 5️⃣ Job / Company Suggestions
    companies = fetch_jobs(job_text)

    # 6️⃣ Full AI Career Report Generation
    report = generate_full_report(
        semantic_data=semantic_data,
        skills=skills,
        gaps=gaps,
        salary_data=salary_data,
        companies=companies,
        job_text=job_text
    )

    # ---------------- SAVE TO DATABASE ----------------

    analysis = Analysis(
        user_id=current_user.id,
        score=semantic_data["overall_probability"],  # must be single number
        salary=salary_data["range_high"],            # store top salary as numeric/string
        resume_name=filename
    )

    db.session.add(analysis)
    db.session.commit()

    # ---------------- RENDER RESULT ----------------
    return render_template(
        "result.html",
        report=report
    )




@app.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("home"))


# ---------- RUN APP ----------
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)

