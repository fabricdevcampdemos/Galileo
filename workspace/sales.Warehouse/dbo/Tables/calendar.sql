CREATE TABLE [dbo].[calendar] (
    [Date]            DATE         NULL,
    [DateKey]         INT          NULL,
    [Year]            INT          NULL,
    [Quarter]         VARCHAR (50) NULL,
    [Month]           VARCHAR (50) NULL,
    [Day]             INT          NULL,
    [MonthInYear]     VARCHAR (50) NULL,
    [MonthInYearSort] INT          NULL,
    [DayOfWeek]       VARCHAR (50) NULL,
    [DayOfWeekSort]   INT          NULL
);


GO