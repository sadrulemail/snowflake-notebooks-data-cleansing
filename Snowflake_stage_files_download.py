from snowflake.snowpark import Session
import os

# ============================================================
# Snowflake Connection // bz19743.ap-southeast-7.aws.snowflakecomputing.com//pvyiubl-lh77790.snowflakecomputing.com
# ============================================================
connection_parameters = {
    "account": "bz19743.ap-southeast-7",
    "user": "jadessel",
    "password": "cS4601[mGGjmu#{+!",
    "warehouse": "COMPUTE_WH",
    "database": "TORGERSON_DW",
    "schema": "FORMATED_SCH",
    "role": "ACCOUNTADMIN"
}

session = Session.builder.configs(connection_parameters).create()

# ============================================================
# Stage and Local Download Path
# ============================================================
STAGE_NAME = "@CSV_CLEAN_DATA"
LOCAL_DIR = r"D:\snowflake_downloads"

os.makedirs(LOCAL_DIR, exist_ok=True)

# ============================================================
# List Files in Stage
# ============================================================
files = session.sql(f"LIST {STAGE_NAME}").collect()

print(f"Found {len(files)} files")

# ============================================================
# Download All Files
# ============================================================
for file in files:
    file_name = file["name"]

    print(f"Downloading: {file_name}")

    session.file.get(
        file_name,
        LOCAL_DIR
    )

print("All files downloaded successfully.")