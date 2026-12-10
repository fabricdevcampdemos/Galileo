CREATE   PROCEDURE [dbo].[refresh_products]
AS
BEGIN
    SET NOCOUNT ON;
    TRUNCATE TABLE [dbo].[products];
    INSERT INTO [dbo].[products]
      ([ProductId], [Product], [Category])
        SELECT [p].[ProductId], [p].[Product], [p].[Category]
        FROM [sales_silver].[dbo].[products] AS [p]
END;

GO