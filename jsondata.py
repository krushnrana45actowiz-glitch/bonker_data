import json
from urllib.parse import urljoin  # join base URL with product handle safely

# open and load JSON file
with open("bonker.json", "r", encoding="utf-8") as f:
    data1 = json.load(f)

finaldata = []  # final output list

baseUrl = "https://www.bonkerscorner.com/products/"  # base product URL

# loop through products (empty list if key not found)
for i in data1.get("products", []):
    handle = i.get("handle")  # product slug (used in URL)

    product_url = urljoin(baseUrl, handle)  # create full product URL

    variants = []         # store variant names (size etc.)
    variant_values = []   # store detailed variant info

    # loop through each variant
    for variant in i.get("variants", []):
        size = variant.get("public_title")  # variant name
        variants.append(size)

        variant_id = variant.get("id")  # unique variant id
        
        # convert price from paise/cents to actual value
        variant_price = round(variant.get("price", 0) / 100, 2)

        # append variant details
        variant_values.append({
            "variantName": size,
            "variantId": variant_id,
            "variantUrl": f"{product_url}?variant={variant_id}",  # variant specific URL
            "variantPrice": variant_price
        })

    # take first variant price as product price
    product_price = round(i.get("variants")[0].get("price", 0) / 100, 2)

    # append product data
    finaldata.append({
        "productName": handle.replace("-", " ").title(),  # clean product name
        "vendor": i.get("vendor"),
        "productUrl": product_url,
        "productPrice": product_price,
        "variantCount": len(i.get("variants", [])),  # number of variants
        
        # variant options structure
        "variantOptions": [
            {
                "optionName": "Size",
                "optionValues": variants
            }
        ],
        "variants": variant_values
    })

print(finaldata)  # print result for checking

# save output JSON file
with open("datajson.json", "w", encoding="utf-8") as f:
    json.dump(finaldata, f, indent=4, ensure_ascii=False)

print("Insert")  # confirmation message