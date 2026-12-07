from Prototype import app, votedb

def auto_create_tables():
    cursor = votedb.cursor()
    init_tables = [
        """
        CREATE TABLE IF NOT EXISTS `Election` (
          `Id` int NOT NULL AUTO_INCREMENT,
          `Name` varchar(255) NOT NULL,
          `StartDate` datetime NOT NULL,
          `EndDate` datetime NOT NULL,
          PRIMARY KEY (`Id`)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
        """,
        """
        CREATE TABLE IF NOT EXISTS `Officials` (
          `OfficialUId` varchar(38) NOT NULL,
          `FirstName` varchar(50) NOT NULL,
          `Surname` varchar(50) NOT NULL,
          `Email` varchar(255) NOT NULL,
          `PwdHash` varchar(255) NOT NULL,
          `IsAdmin` tinyint(1) DEFAULT '0',
          PRIMARY KEY (`OfficialUId`),
          UNIQUE KEY `Email` (`Email`)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
        """,
        """
        CREATE TABLE IF NOT EXISTS `political_party` (
          `UId` varchar(38) NOT NULL,
          `Name` varchar(255) NOT NULL,
          PRIMARY KEY (`UId`)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
        """,
        """
        CREATE TABLE IF NOT EXISTS `users` (
          `UserUId` varchar(38) NOT NULL,
          `FirstName` varchar(50) DEFAULT NULL,
          `Surname` varchar(50) DEFAULT NULL,
          `Email` varchar(255) NOT NULL,
          `PwdHash` varchar(255) NOT NULL,
          `EligibleToVote` tinyint(1) DEFAULT '1',
          `HasVoted` tinyint(1) DEFAULT '0',
          `otp_secret` varchar(255) DEFAULT NULL,
          PRIMARY KEY (`UserUId`),
          UNIQUE KEY `Email` (`Email`)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
        """,
        """
        CREATE TABLE IF NOT EXISTS `vote` (
          `VoteId` varchar(38) NOT NULL,
          `PoliticalPartyID` varchar(38) NOT NULL,
          `VoteTimestamp` datetime NOT NULL,
          PRIMARY KEY (`VoteId`),
          KEY `PoliticalPartyID` (`PoliticalPartyID`),
          CONSTRAINT `vote_ibfk_1` FOREIGN KEY (`PoliticalPartyID`) REFERENCES `political_party` (`UId`)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
        """,
        """
        INSERT IGNORE INTO `political_party` (`UId`, `Name`) VALUES
        ('party-1', 'Cabinet 1: Unity'),
        ('party-2', 'Cabinet 2: anson'),
        ('party-3', 'Abstain');
        """
    ]
    for sql in init_tables:
        cursor.execute(sql)
    votedb.commit()
    cursor.close()
    print("✅ [SUCCESS] All 5 database tables and 3 voting options initialized!")

if __name__ == '__main__':
    auto_create_tables()
    app.run(debug=True)
