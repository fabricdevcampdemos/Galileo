CREATE TABLE [dbo].[sales] (
    [Date]       DATE            NOT NULL,
    [DateKey]    INT             NOT NULL,
    [CustomerId] INT             NULL,
    [ProductId]  INT             NULL,
    [Sales]      DECIMAL (18, 2) NULL,
    [Quantity]   INT             NULL
);


GO