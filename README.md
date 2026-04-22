# Flights Delay Analysis

At Present this repo consists of files to build a cloud run container invoked by pub/sub topic that processes gcs notification extract bucket and filename, pull data file from gcs and store it in parquet format.

Data transformation scripts also will be stored in this repo and planning to build CI/CD pipeline such that, changes in files that build cloudrun container will deployed automatically for every push to feature branch and changes in tranformation scripts will be loaded to GCS bucket replacing the old scripts.


