MERGE INTO USERS AS target
USING STAGING_USERS AS source
ON target.email = source.email
WHEN MATCHED THEN UPDATE SET target.last_login = source.last_login
WHEN NOT MATCHED THEN INSERT (email, name, country) VALUES (source.email, source.name, source.country);
