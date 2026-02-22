import math as math
import pandas as pd

def Main():
    df = DataImport()
    df = ConsolidateDate(df)
    averages = AverageSnowFall(df)
    Display(df, averages)

def DataImport():
    df = pd.read_csv("4235086.csv", usecols=["CITY", "SNOW", "DATE"])
    return df
    

def AverageSnowFall(df):
    
    # total snowfall per city per year
    yearly_totals = df.groupby(["CITY", "YEAR"])["SNOW"].sum()  
    # average of those yearly totals per city
    yearly_average = yearly_totals.groupby("CITY").mean()
    
    return yearly_average

#change the format of the date from x/x/xxxx to just the year
def ConsolidateDate(df):
    df["DATE"] = pd.to_datetime(df["DATE"])
    df["YEAR"] = df["DATE"].dt.year
    return df


def RexburgSnow(df):
    rexburg_snow_this_year = df[(df["CITY"] == "Rexburg") & (df["YEAR"] == 2026)]
    return rexburg_snow_this_year["SNOW"].sum()

def DriggsSnow(df):
    rexburg_snow_this_year = df[(df["CITY"] == "Driggs") & (df["YEAR"] == 2026)]
    return rexburg_snow_this_year["SNOW"].sum()

def DetermineSnowComparison(average, df):
    this_year = RexburgSnow(df)
    if this_year > average['Rexburg']:
        return "more"
    elif this_year < average['Rexburg']:
        return "less"
    else:
        return "the same amount of"
    



def Display(df, average):
    print(f"Rexburg Average Snow Amount:{average['Rexburg']} inches")
    print(f"Driggs Average Snow Amount:{average['Driggs']} inches")
    print(f"Rexburg Snow This Year: {RexburgSnow(df)} inches")
    print(f"Driggs Snow This Year: {DriggsSnow(df)} inches")
    print(f"Rexburg has had {DetermineSnowComparison(average, df)} snow as usual.")

    print("(This Data goes from 1/1/2016 to 2/1/2026. Only one weather station was used as a data source. \nBecause of this, data may not reflect the entirety of each city.)")

Main()