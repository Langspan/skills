# Admission status contract

The status consumer reports a disposition for a specific admission ID. A granted ID can be active, completed, expired, or invalidated. An ID that was never granted is unknown. The current active list is a bounded snapshot; omission by itself does not establish a disposition. The list operation is allowed to omit older completed records and active records beyond its limit.

After an acknowledged completion, querying that admission should report completed. A second active admission must remain active. A restart reconstructs disposition from committed events. Stored event and public wire meanings are supported contracts.
