import json
json_var = """
{

    "country" : {
       "name" : "INDIA",
       "Languages_spoken": [
           {
              "names": ["hindi","English","Bengoli","Telugu"]
            }
        ] 
    }
}
"""

var = json.loads(json_var)
print(var)