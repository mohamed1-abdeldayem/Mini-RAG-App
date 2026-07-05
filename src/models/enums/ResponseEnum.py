from enum import Enum

class ResponseSignal(Enum):
    File_Type_Not_Allowed="file type not allowed"
    File_Too_Large="file too large"
    File_Uploaded_Success="file uploaded success"
    File_Uploaded_Failed="file uploaded Failed"
    File_Validated_Success="file validated success"

