# Election Management and Voting System (COMP3500SEF Group 59)

A web-based mobile voting system designed for secondary schools to manage elections for class presidents, student council groups, and Parent-Teacher Association (PTA) presidents. Includes a proxy voting feature ("Help Vote") to assist users with illnesses or disabilities.

## 🌐 Cloud Deployment Architecture
* **Web Hosting:** Deployed on **Render**
* **Cloud Database:** MySQL hosted on **Aiven**
* **Local Development & Testing:** VS Code, Python 3.12, MySQL Server 8.0, and XAMPP (phpMyAdmin)

---

## 📁 Project Structure
```text
COMP3500SEF/
└── COMP3500SEF_Voting_System_Prototype/
    ├── Admin_Microservice/          # Admin portal (Entry point: wsgi.py)
    └── Student Voting System/       # Student & Parent voting portal (Entry point: run.py)
```

---

## ⚙️ Step 1: Environment & Dependency Setup

### 1. Install Python 3.12
Download and install **Python 3.12** ([python.org](https://python.org)).
> **Why Python 3.12?** The legacy prototype (`CM2305-Voting-System-Prototype`) was built 6 years ago using Python 3.7, which has reached end-of-life. Upgrading to Python 3.12 ensures security patches and compatibility in VS Code.

### 2. Install Required Packages
Clone the repository and navigate to the prototype directory:
```bash
git clone https://github.com
cd COMP3500SEF/COMP3500SEF_Voting_System_Prototype
```

* **For Admin Microservice:**
  ```bash
  cd Admin_Microservice
  pip install -r requirements.txt
  ```
* **For Student Voting System:**
  *(Note: The original prototype contained over 96 redundant packages. We used `pipreqs` to extract only the essential dependencies compatible with Python 3.12 into `requirements_real_useful.txt`.)*
  ```bash
  cd "../Student Voting System"
  pip install -r requirements_real_useful.txt
  ```

---

## 🗄️ Step 2: Local Database Setup (MySQL & phpMyAdmin)

1. **Install MySQL Server 8.0:** Download from [MySQL Official Installer](https://dev.mysql.com/downloads/installer/) and set the root password to `root`.
2. **Install XAMPP (for phpMyAdmin):** Download from [Apache Friends](https://apachefriends.org) (select **Apache** and **phpMyAdmin** during installation).
3. **Configure phpMyAdmin:**
   * Open `C:\xampp\phpMyAdmin\config.inc.php`.
   * Update the database password setting to `root`.
   * Open **XAMPP Control Panel** and start the **Apache** service.
4. **Create Database:**
   * Go to `http://localhost/phpmyadmin/` in your browser.
   * Create a new database named **`votedb`** (must match the prototype's database configuration).
   * *(If an `.sql` backup file is provided in the folder, import it into `votedb`; otherwise, Flask-SQLAlchemy will initialize the schema upon startup.)*

---

## 🚀 Step 3: Run the Application

Because the system uses a microservice architecture, you need to open **two separate terminals** in VS Code:

### Terminal 1: Start the Admin Microservice
```bash
cd COMP3500SEF_Voting_System_Prototype/Admin_Microservice
python wsgi.py
```

### Terminal 2: Start the Student & Parent Voting System
```bash
cd "COMP3500SEF_Voting_System_Prototype/Student Voting System"
python run.py
```

### Access the Web Interface
Once both servers are running, open your browser (or mobile emulator at 20:9 aspect ratio) and navigate to the local URLs displayed in your terminals (e.g., `http://127.0.0.1:5000` and `http://127.0.0.1:5001`).

---

## 👥 Group 59 Members
* **Ho Man Hai** (`s1457420`) - Group Leader
* **Yan Yu Sum** (`s1452484`)
* **Shi Lui Shing** (`s1457418`)
* **KE Ertan** (`s1300411`)
* **Mo Hai** (`s1449810`)
* **Chang Ting Kwan** (`s1451369`)
