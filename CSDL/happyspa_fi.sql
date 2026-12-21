-- MySQL dump 10.13  Distrib 8.0.46, for Win64 (x86_64)
--
-- Host: localhost    Database: happyspa
-- ------------------------------------------------------
-- Server version	8.0.46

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
-- Table structure for table `baocao`
--

DROP TABLE IF EXISTS `baocao`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `baocao` (
  `maBaoCao` varchar(10) NOT NULL,
  `ngayTao` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `loaiBaoCao` varchar(45) NOT NULL,
  `maQuanTriVien` varchar(10) NOT NULL,
  PRIMARY KEY (`maBaoCao`),
  KEY `fk_baocao_maquantrivien` (`maQuanTriVien`),
  CONSTRAINT `fk_baocao_maquantrivien` FOREIGN KEY (`maQuanTriVien`) REFERENCES `nhanvien` (`maNhanVien`) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `baocao`
--

LOCK TABLES `baocao` WRITE;
/*!40000 ALTER TABLE `baocao` DISABLE KEYS */;
INSERT INTO `baocao` VALUES ('BC01','2026-02-01 08:00:00','Báo cáo doanh thu','NV02'),('BC02','2026-03-01 08:00:00','Báo cáo doanh thu','NV02'),('BC03','2026-04-01 08:00:00','Báo cáo doanh thu','NV02'),('BC04','2026-05-01 08:00:00','Báo cáo doanh thu','NV02'),('BC05','2026-06-01 08:00:00','Báo cáo doanh thu','NV02'),('BC06','2026-07-01 08:00:00','Báo cáo doanh thu','NV02'),('BC07','2026-08-01 08:00:00','Báo cáo doanh thu','NV02'),('BC08','2026-09-01 08:00:00','Báo cáo doanh thu','NV02'),('BC09','2026-10-01 08:00:00','Báo cáo doanh thu','NV02'),('BC10','2026-11-25 08:00:00','Báo cáo doanh thu','NV02'),('BC11','2026-02-01 08:15:00','Báo cáo tần suất dịch vụ','NV02'),('BC12','2026-03-01 08:15:00','Báo cáo tần suất dịch vụ','NV02'),('BC13','2026-04-01 08:15:00','Báo cáo tần suất dịch vụ','NV02'),('BC14','2026-05-01 08:15:00','Báo cáo tần suất dịch vụ','NV02'),('BC15','2026-06-01 08:15:00','Báo cáo tần suất dịch vụ','NV02'),('BC16','2026-07-01 08:15:00','Báo cáo tần suất dịch vụ','NV02'),('BC17','2026-08-01 08:15:00','Báo cáo tần suất dịch vụ','NV02'),('BC18','2026-09-01 08:15:00','Báo cáo tần suất dịch vụ','NV02'),('BC19','2026-10-01 08:15:00','Báo cáo tần suất dịch vụ','NV02'),('BC20','2026-11-25 08:15:00','Báo cáo tần suất dịch vụ','NV02');
/*!40000 ALTER TABLE `baocao` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `baocaodoanhthu`
--

DROP TABLE IF EXISTS `baocaodoanhthu`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `baocaodoanhthu` (
  `maBaoCao` varchar(10) NOT NULL,
  `doanhThu` decimal(15,2) NOT NULL,
  PRIMARY KEY (`maBaoCao`),
  CONSTRAINT `fk_baocaodoanhthu_mabaocao` FOREIGN KEY (`maBaoCao`) REFERENCES `baocao` (`maBaoCao`) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `baocaodoanhthu`
--

LOCK TABLES `baocaodoanhthu` WRITE;
/*!40000 ALTER TABLE `baocaodoanhthu` DISABLE KEYS */;
INSERT INTO `baocaodoanhthu` VALUES ('BC01',45200000.00),('BC02',48500000.00),('BC03',51000000.00),('BC04',49800000.00),('BC05',55400000.00),('BC06',60200000.00),('BC07',58900000.00),('BC08',62100000.00),('BC09',64500000.00),('BC10',6580000.00);
/*!40000 ALTER TABLE `baocaodoanhthu` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `baocaotansuatdichvu`
--

DROP TABLE IF EXISTS `baocaotansuatdichvu`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `baocaotansuatdichvu` (
  `maBaoCao` varchar(10) NOT NULL,
  `thongKeTanSuatDichVu` text NOT NULL,
  PRIMARY KEY (`maBaoCao`),
  CONSTRAINT `fk_baocaotansuatdichvu_mabaocao` FOREIGN KEY (`maBaoCao`) REFERENCES `baocao` (`maBaoCao`) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `baocaotansuatdichvu`
--

LOCK TABLES `baocaotansuatdichvu` WRITE;
/*!40000 ALTER TABLE `baocaotansuatdichvu` DISABLE KEYS */;
INSERT INTO `baocaotansuatdichvu` VALUES ('BC11','Tháng 01: DV01 (45 lượt), DV06 (38 lượt), DV09 (30 lượt)'),('BC12','Tháng 02: DV01 (50 lượt), DV02 (41 lượt), DV06 (35 lượt)'),('BC13','Tháng 03: DV06 (52 lượt), DV01 (48 lượt), DV08 (33 lượt)'),('BC14','Tháng 04: DV02 (49 lượt), DV01 (44 lượt), DV09 (40 lượt)'),('BC15','Tháng 05: DV10 (30 lượt), DV01 (55 lượt), DV06 (47 lượt)'),('BC16','Tháng 06: DV03 (42 lượt), DV14 (39 lượt), DV01 (51 lượt)'),('BC17','Tháng 07: DV01 (58 lượt), DV06 (50 lượt), DV07 (36 lượt)'),('BC18','Tháng 08: DV02 (53 lượt), DV08 (45 lượt), DV09 (42 lượt)'),('BC19','Tháng 09: DV04 (28 lượt), DV01 (60 lượt), DV06 (49 lượt)'),('BC20','Tháng 11: DV01 (2 lượt), DV06 (2 lượt), DV08 (2 lượt), DV09 (2 lượt), DV12 (2 lượt)');
/*!40000 ALTER TABLE `baocaotansuatdichvu` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `chitietlichdat`
--

DROP TABLE IF EXISTS `chitietlichdat`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `chitietlichdat` (
  `maDat` varchar(10) NOT NULL,
  `maDichVu` varchar(10) NOT NULL,
  PRIMARY KEY (`maDat`,`maDichVu`),
  KEY `fk_chitietlichdat_maDichVu` (`maDichVu`),
  CONSTRAINT `fk_chitietlichdat_maDat` FOREIGN KEY (`maDat`) REFERENCES `lichdat` (`maLichDat`) ON DELETE RESTRICT ON UPDATE CASCADE,
  CONSTRAINT `fk_chitietlichdat_maDichVu` FOREIGN KEY (`maDichVu`) REFERENCES `dichvu` (`maDichVu`) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `chitietlichdat`
--

LOCK TABLES `chitietlichdat` WRITE;
/*!40000 ALTER TABLE `chitietlichdat` DISABLE KEYS */;
INSERT INTO `chitietlichdat` VALUES ('LD01','DV01'),('LD18','DV01'),('LD03','DV02'),('LD07','DV03'),('LD09','DV04'),('LD16','DV05'),('LD02','DV06'),('LD19','DV06'),('LD06','DV07'),('LD04','DV08'),('LD05','DV09'),('LD20','DV09'),('LD17','DV10'),('LD08','DV11'),('LD10','DV12'),('LD11','DV13'),('LD12','DV14'),('LD13','DV16'),('LD14','DV18'),('LD15','DV19');
/*!40000 ALTER TABLE `chitietlichdat` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `chitietphieudichvu`
--

DROP TABLE IF EXISTS `chitietphieudichvu`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `chitietphieudichvu` (
  `maPhieu` varchar(10) NOT NULL,
  `maDichVu` varchar(10) NOT NULL,
  `donGia` decimal(12,2) NOT NULL,
  PRIMARY KEY (`maPhieu`,`maDichVu`),
  KEY `fk_chitietphieudichvu_maDichVu` (`maDichVu`),
  CONSTRAINT `fk_chitietphieudichvu_maDichVu` FOREIGN KEY (`maDichVu`) REFERENCES `dichvu` (`maDichVu`) ON DELETE RESTRICT ON UPDATE CASCADE,
  CONSTRAINT `fk_chitietphieudichvu_maphieu` FOREIGN KEY (`maPhieu`) REFERENCES `phieudichvu` (`maPhieu`) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `chitietphieudichvu`
--

LOCK TABLES `chitietphieudichvu` WRITE;
/*!40000 ALTER TABLE `chitietphieudichvu` DISABLE KEYS */;
INSERT INTO `chitietphieudichvu` VALUES ('PDV01','DV01',250000.00),('PDV02','DV06',350000.00),('PDV03','DV02',450000.00),('PDV04','DV08',220000.00),('PDV05','DV09',180000.00),('PDV06','DV07',450000.00),('PDV07','DV03',550000.00),('PDV08','DV11',300000.00),('PDV09','DV04',850000.00),('PDV10','DV12',150000.00),('PDV11','DV13',160000.00),('PDV12','DV14',200000.00),('PDV13','DV16',280000.00),('PDV14','DV18',250000.00),('PDV15','DV19',380000.00),('PDV16','DV01',250000.00),('PDV17','DV06',350000.00),('PDV18','DV09',180000.00),('PDV19','DV08',220000.00),('PDV20','DV12',150000.00);
/*!40000 ALTER TABLE `chitietphieudichvu` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `dichvu`
--

DROP TABLE IF EXISTS `dichvu`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `dichvu` (
  `maDichVu` varchar(10) NOT NULL,
  `tenDichVu` varchar(100) NOT NULL,
  `moTa` longtext,
  `moTaChiTiet` longtext,
  `giaDichVu` decimal(12,2) NOT NULL,
  `thoiLuong` int NOT NULL,
  `trangThai` tinyint NOT NULL DEFAULT '1',
  PRIMARY KEY (`maDichVu`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `dichvu`
--

LOCK TABLES `dichvu` WRITE;
/*!40000 ALTER TABLE `dichvu` DISABLE KEYS */;
INSERT INTO `dichvu` VALUES ('DV01','Chăm sóc da mặt cơ bản','Làm sạch sâu, tẩy tế bào chết và đắp mặt nạ dưỡng ẩm','Liệu trình 60 phút gồm các bước: tẩy trang dịu nhẹ, rửa mặt tạo bọt chuyên sâu, tẩy tế bào chết sinh học, xông hơi hút bã nhờn, massage nâng cơ mặt và đắp mặt nạ cấp ẩm phục hồi hàng rào bảo vệ da.',250000.00,60,1),('DV02','Trị mụn chuyên sâu','Lấy nhân mụn chuẩn y khoa kết hợp chiếu ánh sáng sinh học','Quy trình lấy nhân mụn chuẩn y khoa vô khuẩn 100% trong 75 phút, kết hợp sát khuẩn điện tím, thoa tinh chất kháng viêm và chiếu ánh sáng sinh học Bio-Light giúp gom cồi mụn nhanh, ngừa thâm sẹo.',450000.00,75,1),('DV03','Cấy tinh chất Vitamin C','Điện di Vitamin C giúp sáng da, mờ thâm nám','Sử dụng công nghệ điện di Ion đưa tinh chất Vitamin C nguyên chất thẩm thấu sâu vào lớp hạ bì trong 60 phút, hỗ trợ ức chế melanin, làm đều màu da, mờ vết thâm sau mụn và tăng sinh collagen.',550000.00,60,1),('DV04','Trẻ hóa da công nghệ RF','Nâng cơ, xóa nhăn vùng mặt và cổ bằng sóng RF','Ứng dụng sóng tần số vô tuyến RF đa cực tác động nhiệt sâu dưới da trong 90 phút, kích thích tái cấu trúc sợi collagen và elastin, giúp nâng cơ chảy xệ, xóa mờ rãnh cười và nếp nhăn vùng mắt.',850000.00,90,1),('DV05','Peel da sinh học','Tái tạo bề mặt da, cải thiện lỗ chân lông to','Sử dụng hoạt chất AHA/BHA nồng độ chuẩn y khoa trong 45 phút giúp loại bỏ lớp sừng già cỗi, thông thoáng lỗ chân lông, kiểm soát dầu thừa và tái tạo bề mặt da mịn màng, tươi sáng.',600000.00,45,1),('DV06','Massage body tinh dầu','Thư giãn toàn thân với tinh dầu thiên nhiên','Liệu pháp massage Thụy Điển kết hợp tinh dầu thiên nhiên nguyên chất (oải hương, sả chanh hoặc cam ngọt) trong 60 phút giúp giải tỏa căng thẳng thần kinh, thư giãn cơ bắp và cải thiện giấc ngủ.',350000.00,60,1),('DV07','Massage đá nóng','Sử dụng đá núi lửa giúp lưu thông khí huyết, giảm đau mỏi','Sử dụng đá bazan núi lửa tự nhiên được làm nóng ở nhiệt độ chuẩn kết hợp kỹ thuật ấn huyệt toàn thân trong 75 phút, giúp đả thông kinh lạc, tăng cường tuần hoàn máu và giảm đau nhức xương khớp.',450000.00,75,1),('DV08','Massage cổ vai gáy','Trị liệu chuyên sâu vùng cổ vai gáy cho dân văn phòng','Tập trung xoa bóp, bấm huyệt và day ấn chuyên sâu vùng cổ, vai, gáy và lưng trên trong 45 phút, giải phóng các điểm bó cơ do ngồi làm việc lâu, giảm nhanh triệu chứng đau đầu và tê mỏi cánh tay.',220000.00,45,1),('DV09','Gội đầu dưỡng sinh','Gội đầu thảo dược kết hợp bấm huyệt đầu mặt cổ','Gội đầu kết hợp nước nấu từ 12 loại thảo dược tự nhiên (bồ kết, vỏ bưởi, sả, gừng...) cùng kỹ thuật massage bấm huyệt vùng đầu, cổ, vai trong 45 phút giúp sạch gàu, mượt tóc và thư giãn tối đa.',180000.00,45,1),('DV10','Tắm trắng phi thuyền','Ủ trắng toàn thân công nghệ ánh sáng hồng ngoại','Liệu trình 90 phút kết hợp ủ dưỡng tinh chất ngọc trai, sữa non và công nghệ vòm ánh sáng hồng ngoại giúp dưỡng chất thẩm thấu sâu, bật tông da sáng mịn tự nhiên mà không gây bắt nắng hay bào mòn.',1200000.00,90,1),('DV11','Tẩy tế bào chết body','Tẩy da chết bằng muối biển và cà phê nguyên chất','Sử dụng hỗn hợp muối biển khoáng mịn và hạt cà phê Arabica nguyên chất massage toàn thân trong 45 phút, loại bỏ tế bào chết sần sùi, kích thích lưu thông máu và giúp da hấp thụ kem dưỡng tốt hơn.',300000.00,45,1),('DV12','Xông hơi thảo mộc','Giải độc cơ thể bằng lá xông thảo dược tự nhiên','Xông hơi khô hoặc ướt với tinh dầu sả, gừng, lá bạc hà và ngải cứu trong 30 phút giúp giãn nở lỗ chân lông, đào thải độc tố qua tuyến mồ hôi, giải cảm và giảm căng thẳng hiệu quả.',150000.00,30,1),('DV13','Ngâm chân thuốc bắc','Ngâm chân thảo dược kết hợp massage bàn chân','Ngâm chân trong nước ấm pha thang thuốc bắc gia truyền kết hợp massage bấm huyệt lòng bàn chân trong 40 phút, hỗ trợ lưu thông khí huyết, giảm tê bì chân tay và mang lại giấc ngủ sâu.',160000.00,40,1),('DV14','Triệt lông vùng nách','Triệt lông công nghệ Diode Laser không đau rát','Ứng dụng công nghệ Diode Laser bước sóng 808nm hiện đại với đầu làm lạnh Sapphire trong 20 phút, tác động chính xác vào nang lông vùng nách, giúp triệt lông nhẹ nhàng, không đau rát và giảm thâm sạm.',200000.00,20,1),('DV15','Triệt lông tay chân','Triệt lông toàn bộ tay hoặc chân','Liệu trình triệt lông toàn bộ hai tay hoặc hai chân bằng công nghệ Diode Laser trong 45 phút, giúp loại bỏ nang lông tận gốc, se khít lỗ chân lông và duy trì làn da mịn màng dài lâu.',700000.00,45,1),('DV16','Chăm sóc vùng mắt','Giảm quầng thâm và bọng mắt bằng tinh chất peptide','Massage nhẹ nhàng vùng quanh mắt kết hợp điện di tinh chất Peptide và đắp mặt nạ collagen vàng 24K trong 40 phút, giúp giảm quầng thâm, tan bọng mắt và cải thiện vết chân chim.',280000.00,40,1),('DV17','Giảm mỡ bụng chuyên sâu','Massage đánh tan mỡ kết hợp quấn nóng định hình','Kết hợp kỹ thuật massage đánh tan mỡ thủ công chuyên sâu, thoa kem gừng ớt tiêu mỡ và quấn nóng định hình trong 60 phút, hỗ trợ làm săn chắc vùng bụng và thu gọn số đo vòng eo.',650000.00,60,1),('DV18','Dưỡng sinh vùng đầu','Khai thông kinh lạc, giảm stress và mất ngủ','Kỹ thuật day ấn các huyệt đạo quan trọng trên vùng đầu, thái dương và gáy trong 50 phút giúp khai thông khí huyết lên não, giảm áp lực căng thẳng, trị chứng đau nửa đầu và mất ngủ kinh niên.',250000.00,50,1),('DV19','Liệu trình thải độc chì','Hút chì thải độc tố cho da hay trang điểm','Sử dụng máy siêu âm đầu dò kết hợp viên nang thải độc chuyên dụng trong 60 phút để hút sạch chì, cặn trang điểm và bụi mịn tích tụ sâu dưới lỗ chân lông, trả lại làn da khỏe khoắn, sáng sạch.',380000.00,60,1),('DV20','Combo thư giãn toàn diện','Xông hơi, massage đá nóng và chăm sóc da mặt cơ bản','Gói trải nghiệm trọn vẹn 120 phút bao gồm: 30 phút xông hơi thảo mộc giải độc, 60 phút massage body đá nóng thư giãn toàn thân và 30 phút chăm sóc da mặt cơ bản cấp ẩm chuyên sâu.',790000.00,120,0);
/*!40000 ALTER TABLE `dichvu` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `hethong`
--

DROP TABLE IF EXISTS `hethong`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `hethong` (
  `maHeThong` varchar(10) NOT NULL,
  `tenSpa` varchar(100) NOT NULL,
  `thueVAT` decimal(5,2) NOT NULL,
  `gioiHanKhach` int NOT NULL,
  `chinhSachGiamGia` longtext,
  `maQuanLySpa` varchar(10) NOT NULL,
  PRIMARY KEY (`maHeThong`),
  UNIQUE KEY `maQuanLySpa_UNIQUE` (`maQuanLySpa`),
  CONSTRAINT `fk_hethong_maquanlyspa` FOREIGN KEY (`maQuanLySpa`) REFERENCES `nhanvien` (`maNhanVien`) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `hethong`
--

LOCK TABLES `hethong` WRITE;
/*!40000 ALTER TABLE `hethong` DISABLE KEYS */;
INSERT INTO `hethong` VALUES ('HT01','Happy Spa & Clinic',8.00,15,'Giảm 10% cho hóa đơn từ 1.000.000đ; Giảm 5% cho khách đặt lịch trước.','NV01');
/*!40000 ALTER TABLE `hethong` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `hoadon`
--

DROP TABLE IF EXISTS `hoadon`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `hoadon` (
  `maHoaDon` varchar(10) NOT NULL,
  `ngayThanhToan` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `phuongThucThanhToan` varchar(45) NOT NULL,
  `thueVAT` decimal(5,2) NOT NULL,
  `giamGia` decimal(12,2) NOT NULL DEFAULT '0.00',
  `tongTien` decimal(12,2) NOT NULL,
  `maPhieu` varchar(10) NOT NULL,
  `maThuNgan` varchar(10) NOT NULL,
  PRIMARY KEY (`maHoaDon`),
  KEY `fk_hoadon_maphieu` (`maPhieu`),
  KEY `fk_hoadon_mathungan` (`maThuNgan`),
  CONSTRAINT `fk_hoadon_maphieu` FOREIGN KEY (`maPhieu`) REFERENCES `phieudichvu` (`maPhieu`) ON DELETE RESTRICT ON UPDATE CASCADE,
  CONSTRAINT `fk_hoadon_mathungan` FOREIGN KEY (`maThuNgan`) REFERENCES `nhanvien` (`maNhanVien`) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `hoadon`
--

LOCK TABLES `hoadon` WRITE;
/*!40000 ALTER TABLE `hoadon` DISABLE KEYS */;
INSERT INTO `hoadon` VALUES ('HD01','2026-11-01 10:15:00','Tiền mặt',8.00,0.00,270000.00,'PDV01','NV06'),('HD02','2026-11-02 11:15:00','Chuyển khoản',8.00,0.00,378000.00,'PDV02','NV06'),('HD03','2026-11-03 15:30:00','Thẻ tín dụng',8.00,20000.00,464400.00,'PDV03','NV07'),('HD04','2026-11-04 16:30:00','Tiền mặt',8.00,0.00,237600.00,'PDV04','NV07'),('HD05','2026-11-05 10:30:00','Ví điện tử',8.00,0.00,194400.00,'PDV05','NV08'),('HD06','2026-11-06 12:30:00','Chuyển khoản',8.00,20000.00,464400.00,'PDV06','NV06'),('HD07','2026-11-07 14:45:00','Thẻ tín dụng',8.00,50000.00,540000.00,'PDV07','NV07'),('HD08','2026-11-08 17:00:00','Tiền mặt',8.00,0.00,324000.00,'PDV08','NV08'),('HD09','2026-11-09 12:15:00','Chuyển khoản',8.00,50000.00,864000.00,'PDV09','NV06'),('HD10','2026-11-10 15:15:00','Tiền mặt',8.00,0.00,162000.00,'PDV10','NV07'),('HD11','2026-11-11 09:50:00','Ví điện tử',8.00,0.00,172800.00,'PDV11','NV08'),('HD12','2026-11-12 15:35:00','Tiền mặt',8.00,0.00,216000.00,'PDV12','NV06'),('HD13','2026-11-13 12:25:00','Chuyển khoản',8.00,0.00,302400.00,'PDV13','NV07'),('HD14','2026-11-14 18:00:00','Ví điện tử',8.00,0.00,270000.00,'PDV14','NV08'),('HD15','2026-11-15 09:45:00','Chuyển khoản',8.00,30000.00,378000.00,'PDV15','NV06'),('HD16','2026-11-18 11:20:00','Tiền mặt',8.00,0.00,270000.00,'PDV16','NV07'),('HD17','2026-11-19 15:30:00','Chuyển khoản',8.00,0.00,378000.00,'PDV17','NV08'),('HD18','2026-11-20 17:05:00','Ví điện tử',8.00,0.00,194400.00,'PDV18','NV06'),('HD19','2026-11-21 11:55:00','Tiền mặt',8.00,0.00,237600.00,'PDV19','NV07'),('HD20','2026-11-22 16:25:00','Tiền mặt',8.00,0.00,162000.00,'PDV20','NV08');
/*!40000 ALTER TABLE `hoadon` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `khachhang`
--

DROP TABLE IF EXISTS `khachhang`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `khachhang` (
  `maKhachHang` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `ho` varchar(45) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL,
  `ten` varchar(45) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL,
  `soDienThoai` varchar(10) CHARACTER SET utf8mb3 COLLATE utf8mb3_general_ci NOT NULL,

  `matKhau` varchar(255) NOT NULL DEFAULT '123456',
  `email` varchar(100) DEFAULT NULL,

  PRIMARY KEY (`maKhachHang`),
  UNIQUE KEY `soDienThoai_UNIQUE` (`soDienThoai`),
  UNIQUE KEY `email` (`email`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `khachhang`
--

LOCK TABLES `khachhang` WRITE;
/*!40000 ALTER TABLE `khachhang` DISABLE KEYS */;
INSERT INTO `khachhang` VALUES ('KH01','Nguyễn','Thị Hồng','0912000001','123456','hong.nt01@gmail.com',2),('KH02','Trần','Văn Hùng','0912000002','123456','hung.tv02@gmail.com',2),('KH03','Lê','Thị Bích','0912000003','123456','bich.lt03@gmail.com',2),('KH04','Phạm','Minh Khoa','0912000004','123456','khoa.pm04@gmail.com',2),('KH05','Hoàng','Thị Loan','0912000005','123456','loan.ht05@gmail.com',2),('KH06','Phan','Quốc Bảo','0912000006','123456','bao.pq06@gmail.com',2),('KH07','Vũ','Thị Hạnh','0912000007','123456','hanh.vt07@gmail.com',2),('KH08','Đặng','Tuấn Kiệt','0912000008','123456','kiet.dt08@gmail.com',2),('KH09','Bùi','Thị Trang','0912000009','123456','trang.bt09@gmail.com',2),('KH10','Đỗ','Hoàng Phúc','0912000010','123456','phuc.dh10@gmail.com',2),('KH11','Hồ','Ngọc Diệp','0912000011','123456','diep.hn11@gmail.com',2),('KH12','Ngô','Gia Huy','0912000012','123456','huy.ng12@gmail.com',2),('KH13','Dương','Thị Nhung','0912000013','123456','nhung.dt13@gmail.com',2),('KH14','Lý','Thanh Phong','0912000014','123456','phong.lt14@gmail.com',2),('KH15','Trương','Cẩm Tú','0912000015','123456','tu.tc15@gmail.com',2),('KH16','Võ','Đức Thắng','0912000016','123456','thang.vd16@gmail.com',2),('KH17','Trịnh','Thanh Vân','0912000017','123456','van.tt17@gmail.com',2),('KH18','Đinh','Công Danh','0912000018','123456','danh.dc18@gmail.com',2),('KH19','Lâm','Tuyết Nhi','0912000019','123456','nhi.lt19@gmail.com',2),('KH20','Mai','Anh Thư','0912000020','123456','thu.ma20@gmail.com',2);

INSERT INTO `khachhang` VALUES ('KH01','Nguyễn','Thị Hồng','0912000001','123456','hong.nt01@gmail.com'),('KH02','Trần','Văn Hùng','0912000002','123456','hung.tv02@gmail.com'),('KH03','Lê','Thị Bích','0912000003','123456','bich.lt03@gmail.com'),('KH04','Phạm','Minh Khoa','0912000004','123456','khoa.pm04@gmail.com'),('KH05','Hoàng','Thị Loan','0912000005','123456','loan.ht05@gmail.com'),('KH06','Phan','Quốc Bảo','0912000006','123456','bao.pq06@gmail.com'),('KH07','Vũ','Thị Hạnh','0912000007','123456','hanh.vt07@gmail.com'),('KH08','Đặng','Tuấn Kiệt','0912000008','123456','kiet.dt08@gmail.com'),('KH09','Bùi','Thị Trang','0912000009','123456','trang.bt09@gmail.com'),('KH10','Đỗ','Hoàng Phúc','0912000010','123456','phuc.dh10@gmail.com'),('KH11','Hồ','Ngọc Diệp','0912000011','123456','diep.hn11@gmail.com'),('KH12','Ngô','Gia Huy','0912000012','123456','huy.ng12@gmail.com'),('KH13','Dương','Thị Nhung','0912000013','123456','nhung.dt13@gmail.com'),('KH14','Lý','Thanh Phong','0912000014','123456','phong.lt14@gmail.com'),('KH15','Trương','Cẩm Tú','0912000015','123456','tu.tc15@gmail.com'),('KH16','Võ','Đức Thắng','0912000016','123456','thang.vd16@gmail.com'),('KH17','Trịnh','Thanh Vân','0912000017','123456','van.tt17@gmail.com'),('KH18','Đinh','Công Danh','0912000018','123456','danh.dc18@gmail.com'),('KH19','Lâm','Tuyết Nhi','0912000019','123456','nhi.lt19@gmail.com'),('KH20','Mai','Anh Thư','0912000020','123456','thu.ma20@gmail.com');

/*!40000 ALTER TABLE `khachhang` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `lichdat`
--

DROP TABLE IF EXISTS `lichdat`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `lichdat` (
  `maLichDat` varchar(10) NOT NULL,
  `ngayDat` date NOT NULL,
  `gioBatDau` time NOT NULL,
  `trangThai` varchar(45) NOT NULL,
  `maKhachHang` varchar(10) NOT NULL,
  `maLeTan` varchar(10) NOT NULL,
  `maKyThuatVien` varchar(10) DEFAULT NULL,
  PRIMARY KEY (`maLichDat`),
  KEY `fk_lichdat_makhachang` (`maKhachHang`),
  KEY `fk_lichdat_letan` (`maLeTan`),
  KEY `fk_lichdat_kythuatvien` (`maKyThuatVien`),
  CONSTRAINT `fk_lichdat_kythuatvien` FOREIGN KEY (`maKyThuatVien`) REFERENCES `nhanvien` (`maNhanVien`) ON DELETE RESTRICT ON UPDATE CASCADE,
  CONSTRAINT `fk_lichdat_letan` FOREIGN KEY (`maLeTan`) REFERENCES `nhanvien` (`maNhanVien`) ON DELETE RESTRICT ON UPDATE CASCADE,
  CONSTRAINT `fk_lichdat_makhachang` FOREIGN KEY (`maKhachHang`) REFERENCES `khachhang` (`maKhachHang`) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `lichdat`
--

LOCK TABLES `lichdat` WRITE;
/*!40000 ALTER TABLE `lichdat` DISABLE KEYS */;
INSERT INTO `lichdat` VALUES ('LD01','2026-11-01','09:00:00','Đã hoàn thành','KH01','NV03','NV09'),('LD02','2026-11-02','10:00:00','Đã hoàn thành','KH02','NV03','NV10'),('LD03','2026-11-03','14:00:00','Đã hoàn thành','KH03','NV04','NV11'),('LD04','2026-11-04','15:30:00','Đã hoàn thành','KH04','NV04','NV12'),('LD05','2026-11-05','09:30:00','Đã hoàn thành','KH05','NV05','NV13'),('LD06','2026-11-06','11:00:00','Đã hoàn thành','KH06','NV03','NV14'),('LD07','2026-11-07','13:30:00','Đã hoàn thành','KH07','NV04','NV15'),('LD08','2026-11-08','16:00:00','Đã hoàn thành','KH08','NV05','NV16'),('LD09','2026-11-09','10:30:00','Đã hoàn thành','KH09','NV03','NV17'),('LD10','2026-11-10','14:30:00','Đã hoàn thành','KH10','NV04','NV18'),('LD11','2026-11-11','09:00:00','Đã hoàn thành','KH11','NV05','NV19'),('LD12','2026-11-12','15:00:00','Đã hoàn thành','KH12','NV03','NV20'),('LD13','2026-11-13','11:30:00','Đã hoàn thành','KH13','NV04','NV09'),('LD14','2026-11-14','17:00:00','Đã hoàn thành','KH14','NV05','NV10'),('LD15','2026-11-15','08:30:00','Đã hoàn thành','KH15','NV03','NV11'),('LD16','2026-11-16','10:00:00','Đã hủy','KH16','NV04',NULL),('LD17','2026-11-17','14:00:00','Đã hủy','KH17','NV05',NULL),('LD18','2026-12-01','09:00:00','Đã xác nhận','KH18','NV03','NV12'),('LD19','2026-12-02','10:30:00','Chờ xác nhận','KH19','NV04',NULL),('LD20','2026-12-03','15:00:00','Chờ xác nhận','KH20','NV05',NULL);
/*!40000 ALTER TABLE `lichdat` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `nhanvien`
--

DROP TABLE IF EXISTS `nhanvien`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `nhanvien` (
  `maNhanVien` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `chucVu` enum('Quản lý','Quản trị viên','Lễ tân','Thu ngân','Kỹ thuật viên') NOT NULL DEFAULT 'Kỹ thuật viên',
  `ho` varchar(45) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `ten` varchar(45) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `soDienThoai` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci NOT NULL,
  `matKhau` varchar(255) NOT NULL,
  `role_id` int DEFAULT NULL,
  PRIMARY KEY (`maNhanVien`),
  UNIQUE KEY `soDienThoai_UNIQUE` (`soDienThoai`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `nhanvien`
--

LOCK TABLES `nhanvien` WRITE;
/*!40000 ALTER TABLE `nhanvien` DISABLE KEYS */;
INSERT INTO `nhanvien` VALUES ('NV01','Quản lý','Nguyễn','Minh Tuấn','0901000001','123456',1),('NV02','Quản trị viên','Trần','Hoàng Nam','0901000002','123456',4),('NV03','Lễ tân','Lê','Thị Mai','0901000003','123456',3),('NV04','Lễ tân','Phạm','Ngọc Lan','0901000004','123456',3),('NV05','Lễ tân','Võ','Thu Thảo','0901000005','123456',3),('NV06','Thu ngân','Đặng','Thị Hương','0901000006','123456',5),('NV07','Thu ngân','Bùi','Thanh Trúc','0901000007','123456',5),('NV08','Thu ngân','Đỗ','Kim Ngân','0901000008','123456',5),('NV09','Kỹ thuật viên','Hồ','Thị Yến','0901000009','123456',6),('NV10','Kỹ thuật viên','Ngô','Minh Châu','0901000010','123456',6),('NV11','Kỹ thuật viên','Dương','Ngọc Ánh','0901000011','123456',6),('NV12','Kỹ thuật viên','Lý','Thu Hà','0901000012','123456',6),('NV13','Kỹ thuật viên','Trương','Mỹ Linh','0901000013','123456',6),('NV14','Kỹ thuật viên','Phan','Thanh Tâm','0901000014','123456',6),('NV15','Kỹ thuật viên','Vũ','Quỳnh Như','0901000015','123456',6),('NV16','Kỹ thuật viên','Trịnh','Bảo Ngọc','0901000016','123456',6),('NV17','Kỹ thuật viên','Đinh','Thủy Tiên','0901000017','123456',6),('NV18','Kỹ thuật viên','Lâm','Khánh Vy','0901000018','123456',6),('NV19','Kỹ thuật viên','Mai','Phương Thảo','0901000019','123456',6),('NV20','Kỹ thuật viên','Đào','Kiều Oanh','0901000020','123456',6);
/*!40000 ALTER TABLE `nhanvien` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `phieudichvu`
--

DROP TABLE IF EXISTS `phieudichvu`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `phieudichvu` (
  `maPhieu` varchar(10) NOT NULL,
  `ngayLapPhieu` datetime NOT NULL DEFAULT CURRENT_TIMESTAMP,
  `ghiChu` text,
  `phanHoi` text,
  `maDat` varchar(10) DEFAULT NULL,
  `maKhachHang` varchar(10) NOT NULL,
  `maKyThuatVien` varchar(10) NOT NULL,
  PRIMARY KEY (`maPhieu`),
  KEY `fk_phieudichvu_madat_idx` (`maDat`),
  KEY `fk_phieudichvu_makhachhang` (`maKhachHang`),
  KEY `fk_phieudichvu_makythuatvien` (`maKyThuatVien`),
  CONSTRAINT `fk_phieudichvu_madat` FOREIGN KEY (`maDat`) REFERENCES `lichdat` (`maLichDat`),
  CONSTRAINT `fk_phieudichvu_makhachhang` FOREIGN KEY (`maKhachHang`) REFERENCES `khachhang` (`maKhachHang`) ON DELETE RESTRICT ON UPDATE CASCADE,
  CONSTRAINT `fk_phieudichvu_makythuatvien` FOREIGN KEY (`maKyThuatVien`) REFERENCES `nhanvien` (`maNhanVien`) ON DELETE RESTRICT ON UPDATE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `phieudichvu`
--

LOCK TABLES `phieudichvu` WRITE;
/*!40000 ALTER TABLE `phieudichvu` DISABLE KEYS */;
INSERT INTO `phieudichvu` VALUES ('PDV01','2026-11-01 09:05:00','Da nhạy cảm, dùng sản phẩm dịu nhẹ','Nhân viên nhiệt tình, da mịn hơn','LD01','KH01','NV09'),('PDV02','2026-11-02 10:05:00','Tinh dầu oải hương','Rất thư giãn, sẽ quay lại','LD02','KH02','NV10'),('PDV03','2026-11-03 14:05:00','Tập trung vùng trán và cằm','Làm nhẹ tay, không bị sưng','LD03','KH03','NV11'),('PDV04','2026-11-04 15:35:00','Mỏi nhiều vùng vai trái','Đỡ mỏi hẳn sau buổi đầu','LD04','KH04','NV12'),('PDV05','2026-11-05 09:35:00','Không bấm huyệt mạnh','Dịch vụ tốt, không gian yên tĩnh','LD05','KH05','NV13'),('PDV06','2026-11-06 11:05:00','Đá nóng nhiệt độ vừa phải','Rất hài lòng','LD06','KH06','NV14'),('PDV07','2026-11-07 13:35:00','Khách lần đầu trải nghiệm','Da sáng rõ sau khi cấy','LD07','KH07','NV15'),('PDV08','2026-11-08 16:05:00','Dùng muối biển tẩy tế bào','Da mịn màng, thơm','LD08','KH08','NV16'),('PDV09','2026-11-09 10:35:00','Tập trung vùng dưới mắt','Kỹ thuật viên chuyên nghiệp','LD09','KH09','NV17'),('PDV10','2026-11-10 14:35:00','Xông hơi 25 phút','Nhẹ người, thoải mái','LD10','KH10','NV18'),('PDV11','2026-11-11 09:05:00','Ngâm nước ấm 40 độ','Dễ chịu, ngủ ngon hơn','LD11','KH11','NV19'),('PDV12','2026-11-12 15:05:00','Buổi thứ 2 trong liệu trình','Nhanh gọn, không đau','LD12','KH12','NV20'),('PDV13','2026-11-13 11:35:00','Khách thức khuya nhiều','Giảm quầng thâm rõ rệt','LD13','KH13','NV09'),('PDV14','2026-11-14 17:05:00','Kết hợp tinh dầu bạc hà','Rất sảng khoái','LD14','KH14','NV10'),('PDV15','2026-11-15 08:35:00','Da hay trang điểm','Da sạch thoáng hơn nhiều','LD15','KH15','NV11'),('PDV16','2026-11-18 10:15:00','Khách vãng lai','Dịch vụ ổn áp',NULL,'KH16','NV12'),('PDV17','2026-11-19 14:20:00','Khách vãng lai','Sẽ giới thiệu bạn bè',NULL,'KH17','NV13'),('PDV18','2026-11-20 16:10:00','Khách vãng lai','Nhân viên chu đáo',NULL,'KH18','NV14'),('PDV19','2026-11-21 11:00:00','Khách vãng lai','Rất hài lòng với chất lượng',NULL,'KH19','NV15'),('PDV20','2026-11-22 15:45:00','Khách vãng lai','Không gian sạch sẽ',NULL,'KH20','NV16');
/*!40000 ALTER TABLE `phieudichvu` ENABLE KEYS */;
UNLOCK TABLES;
/*!40103 SET TIME_ZONE=@OLD_TIME_ZONE */;

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;

-- Dump completed on 2026-12-21 10:22:07

-- Dump completed on 2026-12-16 21:32:36

