CREATE PROCEDURE [dbo].[refresh_all_tables]
AS
BEGIN
    SET NOCOUNT ON;
    EXEC [dbo].[refresh_products];
    EXEC [dbo].[refresh_customers];
    EXEC [dbo].[refresh_sales];
    EXEC [dbo].[refresh_calendar];
END;

GO