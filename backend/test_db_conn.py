import asyncio
import asyncpg
import urllib.parse

async def test_connect():
    password = urllib.parse.quote_plus("Welcome@123")
    # Try connecting to default 'postgres' database
    print(f"Testing connection with password: Welcome@123 (encoded: {password})")
    try:
        conn = await asyncpg.connect(user='postgres', password='Welcome@123', database='postgres', host='localhost')
        print("SUCCESS: Connected to 'postgres' database with provided credentials.")
        await conn.close()
        
        # Now try 'medical_tourism'
        try:
             conn = await asyncpg.connect(user='postgres', password='Welcome@123', database='medical_tourism', host='localhost')
             print("SUCCESS: Connected to 'medical_tourism' database.")
             await conn.close()
        except Exception as e:
             print(f"FAILED to connect to 'medical_tourism' database: {e}")
             
    except Exception as e:
        print(f"FAILED to connect to 'postgres' database (Authentication issue?): {e}")

if __name__ == "__main__":
    asyncio.run(test_connect())
