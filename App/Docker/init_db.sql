CREATE DATABASE IF NOT EXISTS MusicApp;
USE MusicApp;

CREATE TABLE Artist (
    ArtistID INT PRIMARY KEY,
    FName VARCHAR(20),
    LName VARCHAR(20),
    BDay DATE,
    Collabs VARCHAR(20)
);

CREATE TABLE Album (
    AlbumID INT PRIMARY KEY,
    AlbumTitle VARCHAR(50),
    ArtistID INT,
    FOREIGN KEY (ArtistID) REFERENCES Artist(ArtistID)
);

CREATE TABLE Song (
    SongID INT PRIMARY KEY,
    SongTitle VARCHAR(50),
    AlbumID INT,
    FOREIGN KEY (AlbumID) REFERENCES Album(AlbumID)
);

INSERT INTO Artist VALUES
(1, 'Taylor', 'Swift', '1989-12-13', 'Yes'),
(2, 'Drake', '', '1986-10-24', 'Yes'),
(3, 'Ariana', 'Grande', '1993-06-26', 'Yes'),
(4, 'Bruno', 'Mars', '1985-10-08', 'Yes'),
(5, 'Rihanna', 'Fenty', '1988-02-20', 'Yes'),
(6, 'The Weeknd', '', '1990-02-16', 'Yes');

INSERT INTO Album VALUES
(1, '1989', 1),
(2, 'Views', 2),
(3, 'Thank U, Next', 3),
(4, 'Doo-Wops & Hooligans', 4),
(5, 'Anti', 5),
(6, 'After Hours', 6);

INSERT INTO Song VALUES
(1, 'Shake It Off', 1),
(2, 'One Dance', 2),
(3, '7 Rings', 3),
(4, 'Just the Way You Are', 4),
(5, 'Work', 5),
(6, 'Blinding Lights', 6);