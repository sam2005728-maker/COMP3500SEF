# Election Management and Voting System (COMP3500SEF Group 59)

A web-based mobile voting system designed for secondary schools to manage elections for class presidents, student council groups, and Parent-Teacher Association (PTA) presidents.

We provide **two ways** to access and test our system: **Option 1 (Online Cloud Web via Render)** and **Option 2 (Localhost Setup via VS Code & XAMPP)**.

admin security code: 123gpa444

---

## 🌐 Option 1: Online Cloud Deployment (Render + Aiven)

You can test the live deployed system directly in your browser without any local installation:
* **Student & Parent Voting Portal:** [https://comp3500sef.onrender.com](https://comp3500sef.onrender.com)
* **Admin (Officials) Portal:** [https://comp3500sef-1-admin.onrender.com](https://comp3500sef-1-admin.onrender.com) (Admin Secret Code is: 123gpa444)

> **⏳ Note on Loading Time:** Both services are hosted on Render's free tier. If the servers have been idle, the initial page load may take **30–50 seconds** to wake up. Please wait patiently for the first load, thank you.

---

## 💻 Option 2: Localhost Installation & Run Guide

### 📁 Project Structure
```text
COMP3500SEF/
├── config.inc.php                       # Pre-configured phpMyAdmin file (Localhost + Aiven Cloud DB)
└── COMP3500SEF_Voting_System_Prototype/
    ├── Admin_Microservice/              # Admin portal (Entry point: wsgi.py)
    └── Voting_System/                   # Student & Parent voting portal (Entry point: run.py)
```

### ⚙️ Step 1: Environment & Dependency Setup
1. **Install Python 3.12:** Download and install [Python 3.12](https://python.org).
   > *Why Python 3.12?* The original prototype (`CM2305-Voting-System-Prototype`) was built 6 years ago on Python 3.7 (now end-of-life). Upgrading to Python 3.12 ensures security patches and package compatibility in VS Code.
2. **Clone Repository & Install Packages:**
   ```bash
   git clone https://github.com/sam2005728-maker/COMP3500SEF.git
   cd COMP3500SEF/COMP3500SEF_Voting_System_Prototype
   ```
   * **For Admin Microservice:**
     ```bash
     cd Admin_Microservice
     pip install -r requirements.txt
     ```
   * **For Student Voting System** *(cleaned from 96+ legacy packages via `pipreqs`)*:
     ```bash
     cd ../Voting_System
     pip install -r requirements_real_useful.txt
     ```

---

### 🗄️ Step 2: Database Setup (Local MySQL & Aiven Cloud Inspection)

1. **Install MySQL Server 8.0:** Download from [MySQL Official Installer](https://mysql.com) and set the `root` password to `root`.
2. **Install XAMPP (for phpMyAdmin):** Download [XAMPP](https://apachefriends.org) (select **Apache** and **phpMyAdmin**).
3. **Configure phpMyAdmin (`C:\xampp\phpMyAdmin\config.inc.php`):**
   * Copy the pre-configured **`config.inc.php`** file from the root of this repository and replace the existing file at `C:\xampp\phpMyAdmin\config.inc.php`.
   * *(This configures both your **Localhost MySQL** (`127.0.0.1`) for offline testing and our **Live Aiven Cloud Database** (`defaultdb`) so you can inspect live online data directly inside phpMyAdmin.)*
4. **Create Local Database (`votedb`):**
   * Start **Apache** in XAMPP Control Panel and open `http://localhost/phpmyadmin/`.
   * Select **`127.0.0.1`** in the top-left server dropdown and create a new empty database named **`votedb`**.
   * *(No SQL import is required—running `run.py` in Step 3 will automatically create all 5 tables and initialize default voting options.)*

---

### 🚀 Step 3: Run the Application Locally

Open **two separate terminals** in VS Code:

#### Terminal 1: Start Student & Parent Voting System (Port 5000)
```bash
cd COMP3500SEF_Voting_System_Prototype/Voting_System
python run.py
```

#### Terminal 2: Start Admin Microservice (Port 5001)
```bash
cd COMP3500SEF_Voting_System_Prototype/Admin_Microservice
python wsgi.py
```

#### Access Local Web Interfaces
* **Student & Parent Portal:** [http://127.0.0.1:5000](http://127.0.0.1:5000)
* **Admin (Officials) Portal:** [http://127.0.0.1:5001](http://127.0.0.1:5001)

*(Tip: Open browser DevTools `F12` and toggle the mobile device toolbar at a `20:9` aspect ratio for the intended mobile view.)*

---

## 👥 Group 59 Members
* **Ho Man Hai** (`s1457420`) - Group Leader
* **Yan Yu Sum** (`s1452484`)
* **Shi Lui Shing** (`s1457418`)
* **KE Ertan** (`s1300411`)
* **Mo Hai** (`s1449810`)
* **Chang Ting Kwan** (`s1451369`)
