import pandas as pd
from datetime import datetime
def read_excel(file_path):
    df = pd.read_excel(file_path)
    schema_table_dict = df.groupby('Schema')['Table'].apply(list).to_dict()
    return schema_table_dict
def read_sql(file_path):
    with open(file_path, 'r') as file:
        sql_query = file.read()
    return sql_query
def replace_based_on_file(sql_query, schema, tables, file_name):
    if 'SnowFlake_query.txt' in file_name:
        schema_in_clause = "TABLE_SCHEMA IN ('{}')".format(schema.upper())
        table_in_clause = "TABLE_NAME IN ({})".format(', '.join(["'{}'".format(table.upper()) for table in tables]))
    else:
        schema_in_clause = "tabschema IN ('{}')".format(schema.upper())
        table_in_clause = "tabname IN ({})".format(', '.join(["'{}'".format(table.upper()) for table in tables]))

    modified_sql = sql_query.replace("TABLE_SCHEMA IN ()", schema_in_clause).replace("TABLE_NAME IN ()",
                                                                                     table_in_clause)
    modified_sql = modified_sql.replace("tabschema IN ()", schema_in_clause).replace("tabname IN ()", table_in_clause)

    return modified_sql
def main():
    excel_file_path = 'schema.xlsx'
    sql_file_path1 = 'SRC Metadata query.txt'
    sql_file_path2 = 'SnowFlake_query.txt'

    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    output_file_path = f'output_{timestamp}.txt'

    schema_table_dict = read_excel(excel_file_path)

    sql_query1 = read_sql(sql_file_path1)
    sql_query2 = read_sql(sql_file_path2)

    with open(output_file_path, 'w') as output_file:
        # Generate combined SQL for all schemas
        for schema, tables in schema_table_dict.items():
            modified_sql1 = replace_based_on_file(sql_query1, schema, tables, sql_file_path1)
            modified_sql2 = replace_based_on_file(sql_query2, schema, tables, sql_file_path2)

            output_file.write(f"Modified SQL for schema '{schema.upper()}' (First SQL - SRC Metadata):\n")
            output_file.write(modified_sql1 + "\n\n")
            output_file.write(f"Modified SQL for schema '{schema.upper()}' (Second SQL - Snowflake):\n")
            output_file.write(modified_sql2 + "\n\n")
            output_file.write("=" * 100 + "\n")

    print(f"Output has been written to {output_file_path}")


if __name__ == '__main__':
    main()
