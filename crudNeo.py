import json
from neo4j import GraphDatabase

#Kendall Owens
#7/17/2026
#4.5 Performance Assessment

URI = "neo4j://localhost:7687"
AUTH = ("neo4j", "password1")


#Notify when script is starting
print("Connecting to local Neo4j database...")
driver = GraphDatabase.driver(URI, auth=AUTH)
session = driver.session()

#Create lists to hold each category and product
categoryList =[]
productList = []
reviewList =[]
reviewerList = []

print("Starting JSON import...")
print("Creating Category nodes...")
print("Creating Product nodes...")
print("Creating Reviewer nodes...")
print("Creating Review nodes...")
print("Creating relationships between nodes...")


for line in open('dataset_en_dev.json', 'r'):
    dataSet = json.loads(line)

    category = dataSet["product_category"]
    product_id = dataSet["product_id"]
    review_id = dataSet["review_id"]
    reviewer_id = dataSet["reviewer_id"]
    stars = dataSet["stars"]
    body = dataSet["review_body"]
    title = dataSet["review_title"]

    # Create Category node
    session.run("""
        MERGE (:Category {name: $category})
    """, category=category)

    # Create Product node
    session.run("""
        MERGE (:Product {
            product_id: $product_id,
            category: $category
        })
    """, product_id=product_id, category=category)

    # Create Reviewer node
    session.run("""
        MERGE (:Reviewer {reviewer_id: $reviewer_id})
    """, reviewer_id=reviewer_id)

    # Create Review node
    session.run("""
        MERGE (:Review {
            review_id: $review_id,
            stars: $stars,
            body: $body,
            title: $title
        })
    """, review_id=review_id, stars=stars, body=body, title=title)

    # Relationship: Category -> Product
    session.run("""
        MATCH (c:Category {name: $category})
        MATCH (p:Product {product_id: $product_id})
        MERGE (c)-[:HAS_PRODUCT]->(p)
    """, category=category, product_id=product_id)

    # Relationship: Product -> Review
    session.run("""
        MATCH (p:Product {product_id: $product_id})
        MATCH (r:Review {review_id: $review_id})
        MERGE (p)-[:HAS_REVIEW]->(r)
    """, product_id=product_id, review_id=review_id)

    # Relationship: Reviewer -> Review
    session.run("""
        MATCH (u:Reviewer {reviewer_id: $reviewer_id})
        MATCH (r:Review {review_id: $review_id})
        MERGE (u)-[:WROTE]->(r)
    """, reviewer_id=reviewer_id, review_id=review_id)

print("JSON import complete. All nodes and relationships created.")

#main menu
while True:
    print("""
    1. Create a new node
    2. Create a new relationship
    3. Count Products per Category
    4. Count Reviews per Reviewer
    5. Delete a category
    6. Delete all relationships
    7. Delete all nodes
    8. Exit the program
    """)

    choice = input("Enter choice: ")

    #create node
    if choice == "1":
        print("""
        1. Category
        2. Product
        3. Review
        4. Reviewer
        """)
        listType = input("Select node type: ")
        
        if listType == "1":
            catName = input("Enter a product category: ")
            session.run("CREATE (:Category {name: $name})", name=catName)
            print("Category created.")

        elif listType == "2":
            prodID = input("Enter product ID: ")
            prodCat = input("Enter product category: ")
            session.run("""
                CREATE (:Product {
                    product_id: $id,
                    category: $category
                })
            """, id=prodID, category=prodCat)
            print("Product created.")

        elif listType == "3":
            revID = input("Enter review ID: ")
            stars = int(input("Enter stars: "))
            body = input("Enter review body: ")
            title = input("Enter review title: ")

            session.run("""
                CREATE (:Review {
                    review_id: $review_id,
                    stars: $stars,
                    body: $body,
                    title: $title
                })
            """, review_id=revID, stars=stars, body=body, title=title)
            print("Review created.")

        elif listType == "4":
            reviewerID = input("Enter reviewer ID: ")
            session.run("CREATE (:Reviewer {reviewer_id: $id})", id=reviewerID)
            print("Reviewer created.")

    #create new relationship
    if choice == "2":
        print("""
        Select relationship type:
        1. Category -> Product
        2. Product -> Review
        3. Reviewer -> Review
        """)

        relType = input("Enter relationship type: ")

        # Category -> Product
        if relType == "1":
            catName = input("Enter category name: ")
            prodID = input("Enter product ID: ")

            session.run("""
                MATCH (c:Category {name: $catName})
                MATCH (p:Product {product_id: $prodID})
                MERGE (c)-[:HAS_PRODUCT]->(p)
            """, catName=catName, prodID=prodID)

            print("Relationship created: Category -> Product")

        # Product -> Review
        elif relType == "2":
            prodID = input("Enter product ID: ")
            reviewID = input("Enter review ID: ")

            session.run("""
                MATCH (p:Product {product_id: $prodID})
                MATCH (r:Review {review_id: $reviewID})
                MERGE (p)-[:HAS_REVIEW]->(r)
            """, prodID=prodID, reviewID=reviewID)

            print("Relationship created: Product -> Review")

        # Reviewer -> Review
        elif relType == "3":
            reviewerID = input("Enter reviewer ID: ")
            reviewID = input("Enter review ID: ")

            session.run("""
                MATCH (u:Reviewer {reviewer_id: $reviewerID})
                MATCH (r:Review {review_id: $reviewID})
                MERGE (u)-[:WROTE]->(r)
            """, reviewerID=reviewerID, reviewID=reviewID)

            print("Relationship created: Reviewer -> Review")

    #count products per category
    if choice == "3":
        catName = input("Enter the category name: ")

        result = session.run("""
            MATCH (c:Category {name: $catName})-[:HAS_PRODUCT]->(p:Product)
            RETURN COUNT(p) AS productCount
        """, catName=catName)

        record = result.single()

        if record is None:
            print("Category not found.")
        else:
            print(f"Category '{catName}' has {record['productCount']} products.")



    
    #count number of reviews a reviewer made
    if choice == "4":
        reviewerID = input("Enter the reviewer ID: ")

        result = session.run("""
            MATCH (u:Reviewer {reviewer_id: $reviewerID})-[:WROTE]->(r:Review)
            RETURN COUNT(r) AS reviewCount
        """, reviewerID=reviewerID)

        record = result.single()

        if record is None:
            print("Reviewer not found.")
        else:
            print(f"Reviewer '{reviewerID}' has written {record['reviewCount']} reviews.")

    #delete user specified category
    if choice == "5":
        catName = input("Enter the category name to delete: ")

        # Check if category exists
        result = session.run("""
            MATCH (c:Category {name: $name})
            RETURN c
        """, name=catName)

        if result.single() is None:
            print("Category not found.")
        else:
            session.run("""
                MATCH (c:Category {name: $name})
                DETACH DELETE c
            """, name=catName)

            print(f"Category '{catName}' and its relationships have been deleted.")

    #delete relationships
    if choice == "6":
        print("Deleting all relationships...")

        session.run("""
            MATCH ()-[r]->()
            DELETE r
        """)

        print("All relationships have been deleted.")

    #deletes nodes and relationships
    if choice == "7":
        print("Deleting ALL nodes and relationships...")

        session.run("""
            MATCH (n)
            DETACH DELETE n
        """)

        print("All nodes and relationships have been deleted.")

    if choice == "8":
        print("Exiting program...")

        session.close()
        driver.close()

        print("Disconnected from Neo4j. Goodbye!")
        break


            

