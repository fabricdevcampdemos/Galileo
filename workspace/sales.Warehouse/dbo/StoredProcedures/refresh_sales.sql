CREATE   PROCEDURE [dbo].[refresh_sales]
AS
BEGIN
    SET NOCOUNT ON;
    TRUNCATE TABLE [dbo].[sales];
    INSERT INTO sales([Date], DateKey, CustomerId, ProductId, Quantity, Sales) 
    SELECT 
        [Date], 
        DateKey = (YEAR([Date]) * 10000) + (MONTH([Date]) * 100) + DAY([Date]),
        CustomerId,
        ProductId, 
        Quantity, 
        Sales = SalesAmount
    FROM sales_silver.dbo.invoices 
    INNER JOIN sales_silver.dbo.invoice_details 
    ON sales_silver.dbo.invoices.InvoiceId = sales_silver.dbo.invoice_details.InvoiceId
END;

GO