DROP TABLE IF EXISTS `usuarios`;
CREATE TABLE IF NOT EXISTS `usuarios` (
  `Id` int NOT NULL AUTO_INCREMENT,
  `NombreCompleto` varchar(100) NOT NULL,
  `Username` varchar(100) NOT NULL,
  `Clave` varchar(100) NOT NULL,
  `Correo` varchar(100) NOT NULL,
  `Rol` varchar(25) DEFAULT NULL,
  PRIMARY KEY (`Id`),
  UNIQUE KEY `Username` (`Username`),
  UNIQUE KEY `Correo` (`Correo`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb3;


INSERT INTO `usuarios` (`NombreCompleto`, `Username`, `Clave`, `Correo`, `Rol`) VALUES
('Yesleidis', 'yarrieta', '123', 'yesle@gmail.com', 'Vendedor'),
('yesleidis', 'yesmuñ', '123', 'yesleidis.arrieta@unitecnar.edu.co', 'Administrador');