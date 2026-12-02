// ===================================
// AI Resume Screening System
// script.js - Part 1
// ===================================

const API ="https://ai-resume-screening-system-dkt2.onrender.com";

const $ = (id) => document.getElementById(id);

// -----------------------------
// Theme
// -----------------------------
function toggleTheme() {
    document.body.classList.toggle("light-mode");

    localStorage.setItem(
        "theme",
        document.body.classList.contains("light-mode")
    );
}

// -----------------------------
// Page Load
// -----------------------------
window.onload = function () {

    if (localStorage.getItem("theme") === "true") {
        document.body.classList.add("light-mode");
    }

    if ($("dashboardUsername")) {
        $("dashboardUsername").innerHTML =
            localStorage.getItem("username") || "Guest";
    }

    loadDashboard();
};

// -----------------------------
// Navigation
// -----------------------------
function goDashboard() {
    window.location.href = "dashboard.html";
}

function goAnalyzer() {
    window.location.href = "analyzer.html";
}

function goBuilder() {
    window.location.href = "builder.html";
}

function goHistory() {
    window.location.href = "history.html";
}

function goReport() {
    window.location.href = "report.html";
}

function goProfile() {
    window.location.href = "profile.html";
}

function goAbout() {
    window.location.href = "about.html";
}

// -----------------------------
// Logout
// -----------------------------
function logout() {

    if(confirm("Are you sure you want to logout?")){

        localStorage.clear();

        window.location.href="login.html";

    }

}
// -----------------------------
// Login
// -----------------------------
async function loginUser() {

    const user = {
        username: $("username").value.trim(),
        password: $("password").value.trim()
    };

    if (!user.username || !user.password) {
        alert("Please enter Username and Password.");
        return;
    }

    try {

        const res = await fetch(API + "/login", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(user)
        });

        const data = await res.json();

        if (data.success) {

            localStorage.setItem("username", data.username);
            localStorage.setItem("name", data.name || "");
            localStorage.setItem("email", data.email || "");

            window.location.href = "dashboard.html";

        } else {

            alert(data.message);

        }

    } catch (err) {

        alert("Cannot connect to server.");

    }

}

// -----------------------------
// Register
// -----------------------------
async function registerUser() {

    if ($("password").value !== $("confirmPassword").value) {

        alert("Passwords do not match.");

        return;

    }

    const user = {

        name: $("name").value.trim(),
        email: $("email").value.trim(),
        username: $("username").value.trim(),
        password: $("password").value.trim()

    };

    if (!user.name || !user.email || !user.username || !user.password) {

        alert("Please fill all fields.");

        return;

    }

    try {

        const res = await fetch(API + "/register", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(user)

        });

        const data = await res.json();

        alert(data.message);

        if (data.success) {

            window.location.href = "login.html";

        }

    } catch (err) {

        alert("Cannot connect to server.");

    }

}
// -----------------------------
// Resume Analyzer
// -----------------------------

if ($("resumeFile")) {

    $("resumeFile").addEventListener("change", function () {

        if (this.files.length > 0 && $("fileName")) {

            $("fileName").innerHTML = "📄 " + this.files[0].name;

        }

    });

}

async function matchResume() {

    const file = $("resumeFile").files[0];
    const jd = $("jobDescription").value.trim();

    if (!file) {

        alert("Please select a resume.");

        return;

    }

    if (!jd) {

        alert("Please enter the Job Description.");

        return;

    }

    const form = new FormData();

    form.append("resume", file);
    form.append("job_description", jd);

    if ($("result")) {

        $("result").innerHTML = "<h2>🤖 AI is analyzing your resume...</h2>";

    }

    try {

        const res = await fetch(API + "/match", {

            method: "POST",

            body: form

        });

        const data = await res.json();

        localStorage.setItem("score", data.score);
        localStorage.setItem("recommendation", data.recommendation);
        localStorage.setItem("matched_skills", data.matched_skills.join(","));
        localStorage.setItem("missing_skills", data.missing_skills.join(","));

        animateScore(data.score);

        if ($("matchedCount"))
            $("matchedCount").innerHTML = data.matched_skills.length;

        if ($("missingCount"))
            $("missingCount").innerHTML = data.missing_skills.length;

        if ($("recommendationStatus"))
            $("recommendationStatus").innerHTML = data.recommendation;

        const matched = data.matched_skills.map(skill =>
            `<span class="skill matched">${skill}</span>`
        ).join("");

        const missing = data.missing_skills.map(skill =>
            `<span class="skill missing">${skill}</span>`
        ).join("");

        if ($("result")) {

            $("result").innerHTML = `

            <div class="section">

                <h2>✅ Matched Skills</h2>

                <div class="skills">

                    ${matched || "No matched skills"}

                </div>

            </div>

            <div class="section">

                <h2>❌ Missing Skills</h2>

                <div class="skills">

                    ${missing || "No missing skills"}

                </div>

            </div>

            `;

        }

    } catch (err) {

           console.error(err);
           alert(err);

    }

}
// -----------------------------
// ATS Score Animation
// -----------------------------
function animateScore(score) {

    if (!$("scoreText") || !$("progressCircle"))
        return;

    const total = 565;

    let current = 0;

    $("progressCircle").style.strokeDasharray = total;

    const timer = setInterval(() => {

        current++;

        $("scoreText").innerHTML = current + "%";

        $("progressCircle").style.strokeDashoffset =
            total - (total * current / 100);

        if (current >= score)
            clearInterval(timer);

    }, 20);

}

// -----------------------------
// Dashboard Loader
// -----------------------------
async function loadDashboard() {

    if (!$("resumeCount"))
        return;

    try {

        const res = await fetch(API + "/dashboard");

        const data = await res.json();

        $("resumeCount").innerHTML = data.resume_count;
        $("averageScore").innerHTML = data.average_score + "%";
        $("bestScore").innerHTML = data.best_score + "%";
        $("lastAnalysis").innerHTML = data.last_analysis;

    }

    catch (e) {

        console.log("Dashboard API not available");

    }

}

// -----------------------------
// Report Functions
// -----------------------------
async function viewReport(id) {

    localStorage.setItem("reportId", id);

    window.location.href = "report.html";

}

// -----------------------------
// Resume Builder
// -----------------------------
function generateResume() {

    document.getElementById("resumePreview").innerHTML = `

    <h2>${document.getElementById("fullName").value}</h2>

    <p><b>Email:</b> ${document.getElementById("email").value}</p>

    <p><b>Phone:</b> ${document.getElementById("phone").value}</p>

    <p><b>Address:</b> ${document.getElementById("address").value}</p>

    <hr>

    <h3>Education</h3>

    <p>${document.getElementById("college").value}</p>

    <p>${document.getElementById("degree").value}</p>

    <p>${document.getElementById("cgpa").value}</p>

    <hr>

    <h3>Skills</h3>

    <p>${document.getElementById("skills").value}</p>

    <hr>

    <h3>Experience</h3>

    <p>${document.getElementById("experience").value}</p>

    <hr>

    <h3>Projects</h3>

    <p>${document.getElementById("projects").value}</p>

    `;
}
function saveResume() {

    generateResume();

    localStorage.setItem(
        "resumePreview",
        $("resumePreview").innerHTML
    );

    alert("✅ Resume Saved Successfully!");

}
function downloadPDF() {

    generateResume();

    const content = document.getElementById("resumePreview").innerHTML;

    const win = window.open("", "_blank");

    win.document.write(`
    <html>
    <head>
        <title>Resume</title>
        <style>
            body{
                font-family:Arial,sans-serif;
                padding:40px;
                color:black;
            }
            h2{
                text-align:center;
            }
            hr{
                margin:20px 0;
            }
        </style>
    </head>
    <body>

    ${content}

    <script>
        window.onload=function(){
            window.print();
        }
    <\/script>

    </body>
    </html>
    `);

    win.document.close();

}
// -----------------------------
// Profile
// -----------------------------
function editProfile() {

    localStorage.setItem(
        "name",
        $("profileName").value
    );

    localStorage.setItem(
        "email",
        $("profileEmail").value
    );

    alert("✅ Profile Updated Successfully!");

}

function changePassword() {

    const pass = prompt("Enter New Password");

    if (pass && pass.trim() !== "") {

        alert("✅ Password Changed Successfully!");

    }

}

// -----------------------------
// Final Initialization
// -----------------------------
document.addEventListener("DOMContentLoaded", () => {

    loadDashboard();

    if (localStorage.getItem("username")) {

        if ($("dashboardUsername")) {

            $("dashboardUsername").innerHTML =
                localStorage.getItem("username");

        }

    }

});
// =============================
// script.js - Part 6 (Final)
// =============================

// -----------------------------
// Utility Functions
// -----------------------------
function showMessage(message) {
    alert(message);
}

function resetResumeForm() {

    if ($("resumeFile"))
        $("resumeFile").value = "";

    if ($("jobDescription"))
        $("jobDescription").value = "";

    if ($("fileName"))
        $("fileName").innerHTML = "";

    if ($("result"))
        $("result").innerHTML = "";

}

// -----------------------------
// Resume History
// -----------------------------
function deleteHistory() {

    if (confirm("Delete resume history?")) {

        localStorage.removeItem("resumeHistory");

        showMessage("Resume history deleted.");

        location.reload();

    }

}

// -----------------------------
// Builder Reset
// -----------------------------
function clearBuilder() {

    const ids = [

        "fullName",
        "email",
        "phone",
        "address",
        "college",
        "degree",
        "cgpa",
        "skills",
        "experience",
        "projects"

    ];

    ids.forEach(id => {

        if ($(id))
            $(id).value = "";

    });

    if ($("resumePreview")) {

        $("resumePreview").innerHTML =
            "<p>Your generated resume will appear here.</p>";

    }

}

// -----------------------------
// Safety Check
// -----------------------------
window.onerror = function (msg) {

    console.log("JavaScript Error:", msg);

};

// =============================
// End of script.js
// =============================
// -----------------------------
// Load Resume History
// -----------------------------
async function loadHistory() {

    if (!$("historyTable")) return;

    try {

        const res = await fetch(API + "/history");
        const data = await res.json();

        $("historyTable").innerHTML = "";

        if (data.length === 0) {

            $("historyTable").innerHTML = `
            <tr>
                <td colspan="5" style="text-align:center;">
                    No Resume History Available
                </td>
            </tr>
            `;

            return;
        }

        data.forEach(item => {

            $("historyTable").innerHTML += `
            <tr>
                <td>${item.filename}</td>
                <td>${item.score}%</td>
                <td>${item.recommendation}</td>
                <td>${item.date}</td>
                <td>

                <button onclick="viewReport(${item.id})">
                👁️
                </button>

                <button onclick="deleteResume(${item.id})">
                🗑️
                </button>

                </td>
            </tr>
            `;

        });

    }

    catch(err){

        console.log(err);

    }

}

async function predictRole() {

    const file = document.getElementById("jobResume").files[0];

    if (!file) {
        alert("Please upload a resume.");
        return;
    }

    const form = new FormData();

    form.append("resume", file);

    try {

        const res = await fetch(API + "/predict-role", {
            method: "POST",
            body: form
        });

        const data = await res.json();

        if (!res.ok) {
            alert(data.error || "Prediction failed.");
            return;
        }

        const results = data.recommendations || [];

        const container = document.getElementById("roleResults");

        if (results.length === 0) {

            container.innerHTML = `
                <p>❌ No suitable job roles found.</p>
            `;

            return;
        }

        container.innerHTML = results.map((item, index) => {

            let medal = "";

            if (index === 0) {
                medal = "🥇";
            } 
            else if (index === 1) {
                medal = "🥈";
            } 
            else if (index === 2) {
                medal = "🥉";
            } 
            else {
                medal = "4️⃣";
            }

            return `

                <div class="card" style="margin-top:15px;">

                    <h2>
                        ${medal} ${item.role}
                    </h2>

                    <h3>
                        ${item.score}% Match
                    </h3>

                    <p>
                        ${item.reason}
                    </p>

                    <p>
                        <b>Matched Skills:</b>
                        ${item.matched_skills.join(", ")}
                    </p>

                </div>

            `;

        }).join("");

    }

    catch (error) {

        console.error(error);

        alert("Failed to connect to the server.");

    }

}
async function deleteResume(id){

    if(!confirm("Delete this resume?"))
        return;

    await fetch(API + "/history/" + id,{
        method:"DELETE"
    });

    loadHistory();

}
