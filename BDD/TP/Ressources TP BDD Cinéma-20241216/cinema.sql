-- phpMyAdmin SQL Dump
-- version 4.7.0
-- https://www.phpmyadmin.net/
--
-- Hôte : 127.0.0.1
-- Généré le :  mer. 16 sep. 2020 à 00:10
-- Version du serveur :  5.7.17
-- Version de PHP :  5.6.30

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
SET AUTOCOMMIT = 0;
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Base de données :  `cinema`
--

-- --------------------------------------------------------

--
-- Structure de la table `acteur`
--

CREATE TABLE `acteur` (
  `idacteur` int(4) NOT NULL,
  `nom` varchar(150) DEFAULT NULL,
  `prenom` varchar(50) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

-- --------------------------------------------------------

--
-- Structure de la table `coordonnee`
--

CREATE TABLE `coordonnee` (
  `salle` varchar(30) NOT NULL,
  `adresse` varchar(150) NOT NULL,
  `telephone` int(10) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

-- --------------------------------------------------------

--
-- Structure de la table `film`
--

CREATE TABLE `film` (
  `idfilm` int(4) NOT NULL,
  `titre` varchar(150) NOT NULL,
  `directeur` varchar(30) NOT NULL,
  `annee` year(4) DEFAULT NULL,
  `titre_vo` varchar(150) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

-- --------------------------------------------------------

--
-- Structure de la table `jouedans`
--

CREATE TABLE `jouedans` (
  `idacteur` int(4) NOT NULL,
  `idfilm` int(4) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

-- --------------------------------------------------------

--
-- Structure de la table `seance`
--

CREATE TABLE `seance` (
  `salle` varchar(30) NOT NULL,
  `idfilm` int(4) NOT NULL,
  `horaire` time DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=latin1;

--
-- Index pour les tables déchargées
--

--
-- Index pour la table `acteur`
--
ALTER TABLE `acteur`
  ADD PRIMARY KEY (`idacteur`),
  ADD UNIQUE KEY `Acteur_unique_nom_prénom` (`nom`,`prenom`);

--
-- Index pour la table `coordonnee`
--
ALTER TABLE `coordonnee`
  ADD PRIMARY KEY (`salle`),
  ADD UNIQUE KEY `adresse` (`adresse`);

--
-- Index pour la table `film`
--
ALTER TABLE `film`
  ADD PRIMARY KEY (`idfilm`),
  ADD UNIQUE KEY `Film_unique_titre_directeur` (`titre`,`directeur`);

--
-- Index pour la table `jouedans`
--
ALTER TABLE `jouedans`
  ADD PRIMARY KEY (`idacteur`,`idfilm`),
  ADD KEY `fk_jouedans_idfilm_id` (`idfilm`);

--
-- Index pour la table `seance`
--
ALTER TABLE `seance`
  ADD PRIMARY KEY (`salle`,`idfilm`),
  ADD KEY `fk_seance_film_id` (`idfilm`);

--
-- Contraintes pour les tables déchargées
--

--
-- Contraintes pour la table `jouedans`
--
ALTER TABLE `jouedans`
  ADD CONSTRAINT `fk_jouedans_idacteur_id` FOREIGN KEY (`idacteur`) REFERENCES `acteur` (`idacteur`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `fk_jouedans_idfilm_id` FOREIGN KEY (`idfilm`) REFERENCES `film` (`idfilm`) ON DELETE CASCADE ON UPDATE CASCADE;

--
-- Contraintes pour la table `seance`
--
ALTER TABLE `seance`
  ADD CONSTRAINT `fk_seance_film_id` FOREIGN KEY (`idfilm`) REFERENCES `film` (`idfilm`) ON DELETE CASCADE ON UPDATE CASCADE,
  ADD CONSTRAINT `fk_seance_salle_id` FOREIGN KEY (`salle`) REFERENCES `coordonnee` (`salle`) ON DELETE CASCADE ON UPDATE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
