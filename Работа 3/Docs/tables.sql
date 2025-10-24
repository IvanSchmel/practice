CREATE TABLE DB_Accounts (
    Account_ID INT PRIMARY KEY,
    Login VARCHAR(30) NOT NULL,
    Acc_password VARCHAR(100) NOT NULL
);

CREATE TABLE WorkStatus (
    Status_ID INT PRIMARY KEY,
    Work_Name VARCHAR(50) NOT NULL,
    Work_Level VARCHAR(50) NOT NULL
);

CREATE TABLE Employees (
    E_ID INT PRIMARY KEY,
    E_Name VARCHAR(30) NOT NULL,
    DOB DATE NOT NULL,
    Passport INT NOT NULL,
    Bank_Account VARCHAR(50) NOT NULL,
    Family VARCHAR(50) NOT NULL,
    Health VARCHAR(50) NOT NULL,
    Status_ID INT NOT NULL,
    FOREIGN KEY (Status_ID)
        REFERENCES WorkStatus (Status_ID)
);

CREATE TABLE Door_Access (
    Access_ID INT PRIMARY KEY,
    E_ID INT NOT NULL,
    EnterTime DATETIME NOT NULL,
    Area VARCHAR(30) NOT NULL,
    FOREIGN KEY (E_ID)references Employees (E_ID)
);

CREATE TABLE Partner (
    P_ID INT PRIMARY KEY,
    P_Name VARCHAR(50) NOT NULL,
    Address VARCHAR(50) NOT NULL,
    INN INT NOT NULL,
    Director_Name VARCHAR(50) NOT NULL,
    Contacts VARCHAR(50) NOT NULL,
    Logo VARCHAR(50) NOT NULL,
    Rating FLOAT NOT NULL,
    Sell_Place VARCHAR(100) NOT NULL
);

CREATE TABLE Partner_History (
    Hist_ID INT PRIMARY KEY,
    Partner_ID INT NOT NULL,
    Part_Date DATE NOT NULL,
    Total_Sells INT NOT NULL,
    FOREIGN KEY (Partner_ID)
        REFERENCES Partner (P_ID)
);

CREATE TABLE Department (
    Dep_ID INT PRIMARY KEY,
    D_Name VARCHAR(30) NOT NULL,
    Workers INT NOT NULL
);

CREATE TABLE Production (
    Art_ID INT PRIMARY KEY,
    P_Type VARCHAR(30) NOT NULL,
    P_Name VARCHAR(30) NOT NULL,
    Descrption VARCHAR(30) NOT NULL,
    Image VARCHAR(50) NOT NULL,
    Min_Price INT NOT NULL,
    W_Netto INT NOT NULL,
    W_Brutto INT NOT NULL,
    Certificate VARCHAR(30) NOT NULL,
    Standart_No VARCHAR(30) NOT NULL,
    Made_Time DATETIME NOT NULL,
    Prod_Price INT NOT NULL,
    Department_ID INT NOT NULL,
    Empl_Amount INT NOT NULL,
    FOREIGN KEY (Department_ID)
        REFERENCES Department (Dep_ID)
);

CREATE TABLE Min_Price_History (
    MPH_ID INT PRIMARY KEY,
    Art_ID INT NOT NULL,
    MPH_Date DATE NOT NULL,
    Price INT NOT NULL,
    FOREIGN KEY (Art_ID)
        REFERENCES Production (Art_ID)
);

CREATE TABLE Request (
    Req_ID INT PRIMARY KEY,
    Req_Date DATETIME NOT NULL,
    P_ID INT NOT NULL,
    Discount INT NOT NULL,
    Total_Price INT NOT NULL,
    IsDone BOOL NOT NULL,
    IsPaid BOOL NOT NULL,
    FOREIGN KEY (P_ID)
        REFERENCES Partner (P_ID)
);

CREATE TABLE Request_Details (
    Req_Det_ID INT PRIMARY KEY,
    Art_ID INT NOT NULL,
    Req_ID INT NOT NULL,
    Amount INT NOT NULL,
    Price INT NOT NULL,
    FOREIGN KEY (Art_ID)
        REFERENCES Production (Art_ID),
    FOREIGN KEY (Req_ID)
        REFERENCES Request (Req_ID)
);


CREATE TABLE Importer (
    Importer_ID INT PRIMARY KEY,
    I_Type VARCHAR(30) NOT NULL,
    I_Name VARCHAR(30) NOT NULL,
    INN INT NOT NULL
);

CREATE TABLE ImporterHistory (
    ImporterHist_ID INT PRIMARY KEY,
    ImporterID INT NOT NULL,
    TypeOfMat VARCHAR(30) NOT NULL,
    I_Date DATE NOT NULL,
    Amount INT NOT NULL,
    FOREIGN KEY (ImporterID)
        REFERENCES Importer (Importer_ID)
);

CREATE TABLE Materials (
    Material_ID INT PRIMARY KEY,
    M_Type VARCHAR(30) NOT NULL,
    M_Name VARCHAR(30) NOT NULL,
    Importer_ID INT NOT NULL,
    Amount_InPckg INT NOT NULL,
    Image VARCHAR(30) NOT NULL,
    Units VARCHAR(30) NOT NULL,
    Price INT NOT NULL
);

CREATE TABLE Necessary_Materials (
    Nec_Mat_ID INT PRIMARY KEY,
    Material_ID INT NOT NULL,
    Art_ID INT NOT NULL,
    Amount INT NOT NULL,
    FOREIGN KEY (Material_ID)
        REFERENCES Materials (Material_ID),
    FOREIGN KEY (Art_ID)
        REFERENCES Production (Art_ID)
);


CREATE TABLE Materials_History (
    MatHist_ID INT PRIMARY KEY,
    Material_ID INT NOT NULL,
    MH_Date DATETIME NOT NULL,
    Amount INT NOT NULL,
    FOREIGN KEY (Material_ID)
        REFERENCES Materials (Material_ID)
);

CREATE TABLE Warehouse_Docs (
    Doc_ID INT PRIMARY KEY,
    D_Type VARCHAR(30) NOT NULL,
    D_Date DATETIME NOT NULL,
    Material_ID INT NOT NULL,
    Importer_ID INT NOT NULL,
    Mat_Count INT NOT NULL,
    Current_Count INT NOT NULL,
    FOREIGN KEY (Material_ID)
        REFERENCES Materials (Material_ID),
    FOREIGN KEY (Importer_ID)
        REFERENCES Importer (Importer_ID)
);