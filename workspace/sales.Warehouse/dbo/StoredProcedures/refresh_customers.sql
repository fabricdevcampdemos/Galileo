CREATE   PROCEDURE [dbo].[refresh_customers]
AS
BEGIN
    SET NOCOUNT ON;
    TRUNCATE TABLE [dbo].[customers];    
        INSERT INTO [dbo].[customers] ([CustomerId], [Country], [City], [DOB], [Customer], [CityName], [Age]) 
        SELECT 
            [CustomerId], 
            [Country], 
            CONCAT([City], ', ', [Country]) AS [City],
            [DOB],
            CONCAT([FirstName], ' ', [LastName]) AS [Customer],
            [City] AS [CityName],
            YEAR(CURRENT_TIMESTAMP) - YEAR([DOB]) AS [Age]
        FROM [sales_silver].[dbo].[customers];
    
END;

GO