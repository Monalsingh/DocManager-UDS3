from db.database import get_connection

class DocumentRepository:

    def add_document(self, db_values):
        conn = get_connection()
        cursor = conn.cursor()

        # cursor.execute("""
        #     INSERT INTO documents (
        #     name, path, thumbnail_path, tags, 
        #     description, upload_date, lecture_date, 
        #     total_pages
        #     )
        #     VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        #     """, (
        #         db_values[0],db_values[1], db_values[2],
        #         db_values[3],db_values[4], db_values[5],
        #         db_values[6],db_values[7]
        #     ))

        cursor.execute("""
                    INSERT INTO documents (
                    name, path, thumbnail_path, tags, 
                    description, upload_date, lecture_date, 
                    total_pages
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                    """,db_values)

        conn.commit()
        conn.close()