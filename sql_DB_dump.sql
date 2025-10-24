-- MySQL dump 10.13  Distrib 8.0.43, for Win64 (x86_64)
--
-- Host: localhost    Database: current_db
-- ------------------------------------------------------
-- Server version	9.4.0

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;

--
-- Table structure for table `db_accounts`
--

DROP TABLE IF EXISTS `db_accounts`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `db_accounts` (
  `Account_ID` int NOT NULL,
  `Login` varchar(30) NOT NULL,
  `Acc_password` varchar(100) NOT NULL,
  PRIMARY KEY (`Account_ID`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `db_accounts`
--

LOCK TABLES `db_accounts` WRITE;
/*!40000 ALTER TABLE `db_accounts` DISABLE KEYS */;
INSERT INTO `db_accounts` VALUES (1,'admin','123'),(2,'manager','345'),(3,'manager_2','321'),(4,'warehouse','1234'),(5,'user','25');
/*!40000 ALTER TABLE `db_accounts` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `department`
--

DROP TABLE IF EXISTS `department`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `department` (
  `Dep_ID` int NOT NULL AUTO_INCREMENT,
  `D_Name` varchar(30) NOT NULL,
  `Workers` int NOT NULL,
  PRIMARY KEY (`Dep_ID`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `department`
--

LOCK TABLES `department` WRITE;
/*!40000 ALTER TABLE `department` DISABLE KEYS */;
INSERT INTO `department` VALUES (1,'Цех №1',15),(2,'Отдел продаж',8),(3,'Складской комплекс',5),(4,'Аналитический отдел',3);
/*!40000 ALTER TABLE `department` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `door_access`
--

DROP TABLE IF EXISTS `door_access`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `door_access` (
  `Access_ID` int NOT NULL AUTO_INCREMENT,
  `E_ID` int NOT NULL,
  `EnterTime` datetime NOT NULL,
  `Area` varchar(30) NOT NULL,
  PRIMARY KEY (`Access_ID`),
  KEY `door_access_fk1_idx` (`E_ID`),
  CONSTRAINT `door_access_fk1` FOREIGN KEY (`E_ID`) REFERENCES `employees` (`E_ID`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `door_access`
--

LOCK TABLES `door_access` WRITE;
/*!40000 ALTER TABLE `door_access` DISABLE KEYS */;
INSERT INTO `door_access` VALUES (1,1,'2024-01-15 08:30:00','Главный вход'),(2,1,'2024-01-15 09:15:00','Производственный цех'),(3,3,'2024-01-15 08:45:00','Офисное здание'),(4,3,'2024-01-15 09:00:00','Склад'),(5,2,'2024-01-15 08:20:00','Главный вход');
/*!40000 ALTER TABLE `door_access` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `employees`
--

DROP TABLE IF EXISTS `employees`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `employees` (
  `E_ID` int NOT NULL AUTO_INCREMENT,
  `E_Name` varchar(30) NOT NULL,
  `DOB` date NOT NULL,
  `Passport` int NOT NULL,
  `Bank_Account` varchar(50) NOT NULL,
  `Family` varchar(50) NOT NULL,
  `Health` varchar(50) NOT NULL,
  `Status_ID` int NOT NULL,
  PRIMARY KEY (`E_ID`),
  KEY `emp_fk_1_idx` (`Status_ID`),
  CONSTRAINT `emp_fk_1` FOREIGN KEY (`Status_ID`) REFERENCES `workstatus` (`Status_ID`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `employees`
--

LOCK TABLES `employees` WRITE;
/*!40000 ALTER TABLE `employees` DISABLE KEYS */;
INSERT INTO `employees` VALUES (1,'Иванов А.А.','1985-03-15',451278963,'0.04E+19','Женат','Здоров',1),(2,'Петрова С.В.','1990-07-22',451245789,'0.04E+19','Не замужем','Здоров',2),(3,'Сидоров М.П.','1978-11-30',451236985,'0.04E+19','Женат','Хронические заболевания',3),(4,'Смирнов А.В.','1982-05-18',451269874,'0.04E+19','Холост','Здоров',4),(5,'Кузнецова Е.К.','1995-09-10',451258741,'0.04E+19','Замужем','Здоров',5);
/*!40000 ALTER TABLE `employees` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `importer`
--

DROP TABLE IF EXISTS `importer`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `importer` (
  `Importer_ID` int NOT NULL AUTO_INCREMENT,
  `I_Type` varchar(30) NOT NULL,
  `I_Name` varchar(30) NOT NULL,
  `INN` bigint NOT NULL,
  PRIMARY KEY (`Importer_ID`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `importer`
--

LOCK TABLES `importer` WRITE;
/*!40000 ALTER TABLE `importer` DISABLE KEYS */;
INSERT INTO `importer` VALUES (1,'Производитель','ООО \"ДревПром\"',7701456789),(2,'Дистрибьютор','ООО \"СтройСнаб\"',7702345678),(3,'Импортер','ООИ \"Евро Материалы\"',7703678901);
/*!40000 ALTER TABLE `importer` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `importerhistory`
--

DROP TABLE IF EXISTS `importerhistory`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `importerhistory` (
  `ImporterHist_ID` int NOT NULL AUTO_INCREMENT,
  `ImporterID` int NOT NULL,
  `TypeOfMat` varchar(30) NOT NULL,
  `I_Date` date NOT NULL,
  `Amount` int NOT NULL,
  PRIMARY KEY (`ImporterHist_ID`),
  KEY `im_h_fk1_idx` (`ImporterID`),
  CONSTRAINT `im_h_fk1` FOREIGN KEY (`ImporterID`) REFERENCES `importer` (`Importer_ID`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `importerhistory`
--

LOCK TABLES `importerhistory` WRITE;
/*!40000 ALTER TABLE `importerhistory` DISABLE KEYS */;
INSERT INTO `importerhistory` VALUES (1,1,'Древесина','2024-01-05',1000),(2,2,'Полимеры','2024-01-10',500),(3,3,'Химические составы','2024-01-15',300),(4,1,'Древесина','2024-01-25',800);
/*!40000 ALTER TABLE `importerhistory` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `materials`
--

DROP TABLE IF EXISTS `materials`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `materials` (
  `Material_ID` int NOT NULL AUTO_INCREMENT,
  `M_Type` varchar(30) NOT NULL,
  `M_Name` varchar(30) NOT NULL,
  `Amount_InPckg` int NOT NULL,
  `Image` varchar(30) NOT NULL,
  `Units` varchar(30) NOT NULL,
  `Price` int NOT NULL,
  `MinAllowed` int NOT NULL DEFAULT '10',
  PRIMARY KEY (`Material_ID`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `materials`
--

LOCK TABLES `materials` WRITE;
/*!40000 ALTER TABLE `materials` DISABLE KEYS */;
INSERT INTO `materials` VALUES (1,'ДревесинаДубовая','доска',10,'dub.jpg','м^3',5000,20),(2,'ПолимерыПВХ','основа',20,'pvh.jpg','кг',150,30),(3,'Химия','Защитный лак',5,'lak.jpg','л',800,50),(4,'Клей','Монтажный клей',15,'kley.jpg','кг',300,10),(6,'Клей','Нюхательный клей',100,'daw','л',100,10),(7,'dawafwgeh','gdsbh',100,'daw','кг',1000,150);
/*!40000 ALTER TABLE `materials` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `materials_history`
--

DROP TABLE IF EXISTS `materials_history`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `materials_history` (
  `MatHist_ID` int NOT NULL AUTO_INCREMENT,
  `Material_ID` int NOT NULL,
  `MH_Date` datetime NOT NULL,
  `Amount` int NOT NULL,
  PRIMARY KEY (`MatHist_ID`),
  KEY `mh_fk1_idx` (`Material_ID`),
  CONSTRAINT `mh_fk1` FOREIGN KEY (`Material_ID`) REFERENCES `materials` (`Material_ID`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `materials_history`
--

LOCK TABLES `materials_history` WRITE;
/*!40000 ALTER TABLE `materials_history` DISABLE KEYS */;
INSERT INTO `materials_history` VALUES (1,1,'2024-01-05 12:00:00',1000),(2,2,'2024-01-10 14:30:00',500),(3,3,'2024-01-15 10:15:00',300),(4,1,'2024-01-20 16:45:00',-200),(5,2,'2024-01-25 11:20:00',-150);
/*!40000 ALTER TABLE `materials_history` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `min_price_history`
--

DROP TABLE IF EXISTS `min_price_history`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `min_price_history` (
  `MPH_ID` int NOT NULL AUTO_INCREMENT,
  `Art_ID` int NOT NULL,
  `MPH_Date` date NOT NULL,
  `Price` int NOT NULL,
  PRIMARY KEY (`MPH_ID`),
  KEY `mph_fk1_idx` (`Art_ID`),
  CONSTRAINT `mph_fk1` FOREIGN KEY (`Art_ID`) REFERENCES `production` (`Art_ID`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `min_price_history`
--

LOCK TABLES `min_price_history` WRITE;
/*!40000 ALTER TABLE `min_price_history` DISABLE KEYS */;
INSERT INTO `min_price_history` VALUES (1,1,'2024-01-01',1450),(2,1,'2024-01-10',1500),(3,2,'2024-01-01',2900),(4,2,'2024-01-15',3000),(5,3,'2024-01-01',750),(6,3,'2024-01-20',800);
/*!40000 ALTER TABLE `min_price_history` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `necessary_materials`
--

DROP TABLE IF EXISTS `necessary_materials`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `necessary_materials` (
  `Nec_Mat_ID` int NOT NULL AUTO_INCREMENT,
  `Material_ID` int NOT NULL,
  `Art_ID` int NOT NULL,
  `Amount` int NOT NULL,
  PRIMARY KEY (`Nec_Mat_ID`),
  KEY `nm_fk1_idx` (`Material_ID`),
  KEY `nm_fk2_idx` (`Art_ID`),
  CONSTRAINT `nm_fk1` FOREIGN KEY (`Material_ID`) REFERENCES `materials` (`Material_ID`),
  CONSTRAINT `nm_fk2` FOREIGN KEY (`Art_ID`) REFERENCES `production` (`Art_ID`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `necessary_materials`
--

LOCK TABLES `necessary_materials` WRITE;
/*!40000 ALTER TABLE `necessary_materials` DISABLE KEYS */;
INSERT INTO `necessary_materials` VALUES (1,1,1,2),(2,3,1,1),(3,1,2,3),(4,3,2,2),(5,2,3,4),(6,4,3,1);
/*!40000 ALTER TABLE `necessary_materials` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `partner`
--

DROP TABLE IF EXISTS `partner`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `partner` (
  `P_ID` int NOT NULL AUTO_INCREMENT,
  `P_Name` varchar(50) NOT NULL,
  `Address` varchar(50) NOT NULL,
  `INN` bigint NOT NULL,
  `Director_Name` varchar(50) NOT NULL,
  `Contacts` varchar(50) NOT NULL,
  `Logo` varchar(50) NOT NULL,
  `Rating` float NOT NULL,
  `Sell_Place` varchar(100) NOT NULL,
  PRIMARY KEY (`P_ID`)
) ENGINE=InnoDB AUTO_INCREMENT=8 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `partner`
--

LOCK TABLES `partner` WRITE;
/*!40000 ALTER TABLE `partner` DISABLE KEYS */;
INSERT INTO `partner` VALUES (1,'ООО \'СтройМаркет\'','г. Москва',7701123456,'Семенов П.К.','+79991112233','semenev.jpg',4.5,'Розничный магазин'),(2,'ИП Колесников','г. Санкт-Петербург',7802987654,'Колесников А.В.','+79992223344','kolesnikov.jpg',4.2,'Интернет-магазин'),(3,'ООО \'ЕвроПол\'','г. Казань',7705987654,'Галимов Р.Н.','+79993334455','galimov.jpg',4.7,'Оптовые продажи'),(4,'ИП Сидорова','г. Екатеринбург',6605123456,'Сидорова М.П.','+79994445566','sidorova.jpg',4,'Розничная сеть'),(5,'awdaw','dawd',1234556789,'daws','+79876543211','prikol.png',5,'dawsd'),(6,'wdad','daws',1234567890,'adw','+79112939621','logo.png',4,'daw'),(7,'ghsgaga','gasgag',10000000,'daw','gafs','das',4,'dadas');
/*!40000 ALTER TABLE `partner` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `partner_history`
--

DROP TABLE IF EXISTS `partner_history`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `partner_history` (
  `Hist_ID` int NOT NULL AUTO_INCREMENT,
  `Partner_ID` int NOT NULL,
  `Part_Date` date NOT NULL,
  `Total_Sells` int NOT NULL,
  PRIMARY KEY (`Hist_ID`),
  KEY `phfk1_idx` (`Partner_ID`),
  CONSTRAINT `phfk1` FOREIGN KEY (`Partner_ID`) REFERENCES `partner` (`P_ID`)
) ENGINE=InnoDB AUTO_INCREMENT=17 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `partner_history`
--

LOCK TABLES `partner_history` WRITE;
/*!40000 ALTER TABLE `partner_history` DISABLE KEYS */;
INSERT INTO `partner_history` VALUES (1,1,'2024-01-10',15000),(2,1,'2024-01-20',18000),(3,2,'2024-01-15',90000),(4,3,'2024-01-25',2200000),(5,4,'2024-01-18',750000),(11,5,'2025-10-22',15000),(12,5,'2025-10-22',300000),(13,6,'2025-10-23',0),(14,7,'2025-10-23',300000),(15,7,'2025-10-23',0),(16,5,'2025-10-24',150000);
/*!40000 ALTER TABLE `partner_history` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `production`
--

DROP TABLE IF EXISTS `production`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `production` (
  `Art_ID` int NOT NULL AUTO_INCREMENT,
  `P_Type` varchar(30) NOT NULL,
  `P_Name` varchar(30) NOT NULL,
  `Descrption` varchar(30) NOT NULL,
  `Image` varchar(50) NOT NULL,
  `Min_Price` int NOT NULL,
  `W_Netto` int NOT NULL,
  `W_Brutto` int NOT NULL,
  `Certificate` varchar(30) NOT NULL,
  `Standart_No` varchar(30) NOT NULL,
  `Made_Time` datetime NOT NULL,
  `Prod_Price` int NOT NULL,
  `Department_ID` int NOT NULL,
  `Empl_Amount` int NOT NULL,
  PRIMARY KEY (`Art_ID`),
  KEY `pr_fk1_idx` (`Department_ID`),
  CONSTRAINT `pr_fk1` FOREIGN KEY (`Department_ID`) REFERENCES `department` (`Dep_ID`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `production`
--

LOCK TABLES `production` WRITE;
/*!40000 ALTER TABLE `production` DISABLE KEYS */;
INSERT INTO `production` VALUES (1,'Ламинат','Ламинат \'Премиум\'','Высококачественный ламинат','lam_prem.jpg',1500,8,9,'cert1.pdf','ГОСТ 12345','2024-01-15 10:00:00',1200,1,5),(2,'Паркет','Паркет \'Дуб\'','Натуральный дубовый паркет','park_du.jpg',3000,12,14,'cert2.pdf','ГОСТ 23456','2024-01-20 14:30:00',2500,1,3),(3,'Линолеум','Линолеум \'Комфорт\'','Влагостойкий линолеум','lin_komf.jpg',800,6,7,'cert3.pdf','ГОСТ 34567','2024-01-25 09:15:00',600,1,4);
/*!40000 ALTER TABLE `production` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `request`
--

DROP TABLE IF EXISTS `request`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `request` (
  `Req_ID` int NOT NULL AUTO_INCREMENT,
  `Req_Date` datetime NOT NULL,
  `P_ID` int NOT NULL,
  `Discount` int NOT NULL,
  `Total_Price` int NOT NULL,
  `IsDone` tinyint(1) NOT NULL,
  `IsPaid` tinyint(1) NOT NULL,
  `Manager_ID` int DEFAULT NULL,
  PRIMARY KEY (`Req_ID`),
  KEY `req_fk1_idx` (`P_ID`),
  KEY `req_fk2_idx` (`Manager_ID`),
  CONSTRAINT `req_fk1` FOREIGN KEY (`P_ID`) REFERENCES `partner` (`P_ID`),
  CONSTRAINT `req_fk2` FOREIGN KEY (`Manager_ID`) REFERENCES `employees` (`E_ID`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `request`
--

LOCK TABLES `request` WRITE;
/*!40000 ALTER TABLE `request` DISABLE KEYS */;
INSERT INTO `request` VALUES (1,'2024-01-15 09:00:00',5,0,285000,1,1,1),(2,'2024-01-18 11:30:00',2,0,873000,0,1,2),(3,'2024-01-22 14:15:00',3,0,1674000,0,1,1),(4,'2024-01-25 10:45:00',4,0,720000,0,0,2),(5,'2025-10-22 00:00:00',5,0,0,0,0,NULL);
/*!40000 ALTER TABLE `request` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `request_details`
--

DROP TABLE IF EXISTS `request_details`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `request_details` (
  `Req_Det_ID` int NOT NULL AUTO_INCREMENT,
  `Art_ID` int NOT NULL,
  `Req_ID` int NOT NULL,
  `Amount` int NOT NULL,
  `Price` int NOT NULL,
  PRIMARY KEY (`Req_Det_ID`),
  KEY `reqdet_fk1_idx` (`Req_ID`),
  KEY `reqdet_fk2_idx` (`Art_ID`),
  CONSTRAINT `reqdet_fk1` FOREIGN KEY (`Req_ID`) REFERENCES `request` (`Req_ID`),
  CONSTRAINT `reqdet_fk2` FOREIGN KEY (`Art_ID`) REFERENCES `production` (`Art_ID`)
) ENGINE=InnoDB AUTO_INCREMENT=10 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `request_details`
--

LOCK TABLES `request_details` WRITE;
/*!40000 ALTER TABLE `request_details` DISABLE KEYS */;
INSERT INTO `request_details` VALUES (1,1,1,100,1500),(2,2,1,50,3000),(3,3,2,300,800),(4,1,3,200,1500),(5,2,3,300,3000),(6,3,4,250,800),(7,1,5,1000,1500),(8,1,1,12,1200),(9,1,5,123,151);
/*!40000 ALTER TABLE `request_details` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `warehouse_docs`
--

DROP TABLE IF EXISTS `warehouse_docs`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `warehouse_docs` (
  `Doc_ID` int NOT NULL AUTO_INCREMENT,
  `D_Type` varchar(30) NOT NULL,
  `D_Date` datetime NOT NULL,
  `Material_ID` int NOT NULL,
  `Importer_ID` int NOT NULL,
  `Mat_Count` int NOT NULL,
  `Current_Count` int NOT NULL,
  PRIMARY KEY (`Doc_ID`),
  KEY `whd_fk1_idx` (`Material_ID`),
  KEY `whd_fk2_idx` (`Importer_ID`),
  CONSTRAINT `whd_fk1` FOREIGN KEY (`Material_ID`) REFERENCES `materials` (`Material_ID`),
  CONSTRAINT `whd_fk2` FOREIGN KEY (`Importer_ID`) REFERENCES `importer` (`Importer_ID`)
) ENGINE=InnoDB AUTO_INCREMENT=7 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `warehouse_docs`
--

LOCK TABLES `warehouse_docs` WRITE;
/*!40000 ALTER TABLE `warehouse_docs` DISABLE KEYS */;
INSERT INTO `warehouse_docs` VALUES (1,'Поступление','2024-01-05 12:00:00',1,1,1000,1000),(2,'Поступление','2024-01-10 14:30:00',2,1,500,500),(3,'Поступление','2024-01-15 10:15:00',3,2,300,300),(4,'Списание','2024-01-20 16:45:00',1,2,200,800),(5,'Списание','2024-01-25 11:20:00',2,3,150,350),(6,'Поступление','2025-10-22 00:00:00',1,1,12,0);
/*!40000 ALTER TABLE `warehouse_docs` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `workstatus`
--

DROP TABLE IF EXISTS `workstatus`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `workstatus` (
  `Status_ID` int NOT NULL AUTO_INCREMENT,
  `Work_Name` varchar(50) NOT NULL,
  `Work_Level` varchar(50) NOT NULL,
  PRIMARY KEY (`Status_ID`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `workstatus`
--

LOCK TABLES `workstatus` WRITE;
/*!40000 ALTER TABLE `workstatus` DISABLE KEYS */;
INSERT INTO `workstatus` VALUES (1,'Менеджер по продажам','Старший'),(2,'Менеджер по продажам','Младший'),(3,'Мастер производства','Старший'),(4,'Аналитик','Ведущий'),(5,'Кладовщик','Специалист');
/*!40000 ALTER TABLE `workstatus` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2025-10-24 11:08:35
