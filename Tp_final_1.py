import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# abro el archivo CSV, lo llamo "prod_emp" y lo imprimo para verificar que esté bien leído
prod_emp = pd.read_csv("employee_productivity.csv")
print(prod_emp)

# verifico si hay valores nulos
print(prod_emp.isnull().sum())

# obtengo la lista de columnas y la imprimo
columnas = prod_emp.columns.tolist()
print('La lista de columnas del dataframe es: ', columnas)

print(prod_emp.describe())

# elimino la columna 'ProductivityIndex'
prod_emp.drop('ProductivityIndex', axis=1, inplace=True)
columnas = prod_emp.columns.tolist()
print('Luego de la eliminación, la lista de columnas es: ', columnas)

# nueva columna Productivity Index
valor1 = prod_emp['PerformanceScore'] + prod_emp['Satisfaction']*10
valor2 = valor1 / prod_emp['HoursPerWeek'].replace(0, np.nan)
prod_emp['Productivity_Index'] = valor2

# obtengo la lista de columnas y la imprimo nuevamente para verificar si está la nueva columna recientemente creada
columnas = prod_emp.columns.tolist()
print('Con la creación de la nueva columna, la lista de columnas del dataframe es: ', columnas)
# print(prod_emp['Productivity_Index'])

# redondeo los valores de la columna 'Productivity_Index' a 4 decimales
prod_emp['Productivity_Index'] = prod_emp['Productivity_Index'].round(4)

# y verifico nuevamente si hay valores nulos
print(prod_emp.isnull().sum())

# estandarizo los valores de las columnas categóricas a mayúsculas
prod_emp['Department'] = prod_emp['Department'].str.upper()
prod_emp['Gender'] = prod_emp['Gender'].str.upper()
prod_emp['Education'] = prod_emp['Education'].str.upper()
prod_emp['RemoteWork'] = prod_emp['RemoteWork'].str.upper()
print(prod_emp)

# calculo de la productividad promedio general, por departamento y por tipo de trabajo
prod_promedio_gral = prod_emp['Productivity_Index'].mean().round(4)
print('La productividad promedio general es: ', prod_promedio_gral)
prod_por_depto = prod_emp.groupby('Department')['Productivity_Index'].mean().round(4)
print('La productividad por departamento es: ', prod_por_depto)
prod_por_remote_work = prod_emp.groupby('RemoteWork')['Productivity_Index'].mean().round(4)
print('La productividad por tipo de trabajo remoto es: ', prod_por_remote_work)

# calculo del rendimiento promedio general, por departamento y por tipo de trabajo
rendimiento_gral = prod_emp['PerformanceScore'].mean().round(4)
print('El puntaje de rendimiento promedio general es: ', rendimiento_gral)
rendimiento_por_depto = prod_emp.groupby('Department')['PerformanceScore'].mean().round(4)
print('El puntaje de rendimiento por departamento es: ', rendimiento_por_depto)
rendimiento_por_tipo_trabajo = prod_emp.groupby('RemoteWork')['PerformanceScore'].mean().round(4)
print('El puntaje de rendimiento por tipo de trabajo es: ', rendimiento_por_tipo_trabajo)

# Gráfico de barras de productividad por departamento
prod_por_depto = prod_emp.groupby('Department')['Productivity_Index'].mean()
print('La productividad por departamento es: ', prod_por_depto)
plt.figure()
sns.barplot(x=prod_por_depto.index, y=prod_por_depto.values)
plt.title("Productividad promedio por departamento")
plt.ylabel("Productividad Promedio")
plt.savefig("Productividad promedio por departamento")
plt.show()

# Grafico de productividad según tipo de trabajo remoto
plt.figure()
prod_trabajo_remoto = prod_emp[prod_emp['RemoteWork'] == 'YES']['Productivity_Index'].value_counts().sort_index()
plt.bar(prod_trabajo_remoto.index, prod_trabajo_remoto.values)
plt.title('Productividad por tipo de trabajo remoto')
plt.xlabel('Tipo de trabajo remoto')
plt.ylabel('Cantidad')
plt.savefig('productividad por tipo de trabajo remoto')
plt.show()

# Grafico de productividad según tipo de trabajo presencial
plt.figure()
prod_trabajo_presencial = prod_emp[prod_emp['RemoteWork'] == 'NO']['Productivity_Index'].value_counts().sort_index()
plt.bar(prod_trabajo_presencial.index, prod_trabajo_presencial.values)
plt.title('Productividad por tipo de trabajo presencial')
plt.xlabel('Tipo de trabajo presencial')
plt.ylabel('Cantidad')
plt.savefig('productividad por tipo de trabajo presencial')
plt.show()

# Histogramas de Productividad Índice para trabajo remoto y no remoto
plt.figure()
plt.hist(prod_emp[prod_emp['RemoteWork'] == 'YES']['Productivity_Index'].dropna(), bins=30)
plt.title("Indice de Productividad para trabajo remoto")
plt.xlabel('Productividad Índice')
plt.ylabel('Frecuencia')
plt.savefig('Histograma Indice de Productividad para trabajo remoto')
plt.show()

plt.figure()
plt.hist(prod_emp[prod_emp['RemoteWork'] == 'NO']['Productivity_Index'].dropna(), bins=30)
plt.title("Indice de Productividad para trabajo no remoto")
plt.xlabel('Productividad Índice')
plt.ylabel('Frecuencia')
plt.savefig('Histograma Indice de Productividad para trabajo no remoto')
plt.show()

# Gráfico de barras de medida de rendimiento por departamento
rendimiento_por_depto = prod_emp.groupby('Department')['PerformanceScore'].mean()
print('El rendimiento por departamento es: ', rendimiento_por_depto)
plt.figure()
sns.barplot(x=rendimiento_por_depto.index, y=rendimiento_por_depto.values)
plt.title("Rendimiento promedio por departamento")
plt.ylabel("Rendimiento Promedio")
plt.savefig("Rendimiento promedio por departamento")
plt.show()

# Histogramas de Rendimiento para trabajo remoto y no remoto
plt.figure()
plt.hist(prod_emp[prod_emp['RemoteWork'] == 'YES']['PerformanceScore'].dropna(), bins=30)
plt.title("Rendimiento para trabajo remoto")
plt.xlabel('Rendimiento Índice')
plt.ylabel('Frecuencia')
plt.savefig('Histograma Rendimiento para trabajo remoto')
plt.show()

plt.figure()
plt.hist(prod_emp[prod_emp['RemoteWork'] == 'NO']['PerformanceScore'].dropna(), bins= 30)
plt.title("Rendimiento para trabajo no remoto")
plt.xlabel('Rendimiento Índice')
plt.ylabel('Frecuencia')
plt.savefig('Histograma Rendimiento para trabajo no remoto')
plt.show()

# Violinplot por Tipo de Trabajo midiendo la productividad
plt.figure()
sns.violinplot(x="RemoteWork", y="Productivity_Index", data=prod_emp)
plt.title("Violinplot por Tipo de Trabajo")
plt.savefig("Violinplot por Tipo de Trabajo")
plt.show()

# Boxplot por Tipo de Trabajo midiendo la productividad
plt.figure()
sns.boxplot(x="RemoteWork", y="Productivity_Index", data=prod_emp)
plt.title("Boxplot por Tipo de Trabajo")
plt.savefig("Boxplot por Tipo de Trabajo")
plt.show()

# Grafico Diagrama de violín y caja combinados
plt.figure()
sns.violinplot(x='RemoteWork', y='Productivity_Index', data=prod_emp, inner=None, color='skyblue')
sns.boxplot(x='RemoteWork', y='Productivity_Index', data=prod_emp, showfliers=True, width=0.2, color='white')
plt.title('Diagrama de violín y caja combinados')
plt.savefig("Diagrama de violín y caja combinados")
plt.show()


#Grafico Violinplot por Tipo de Trabajo midiendo el rendimiento
sns.violinplot(x="RemoteWork", y="PerformanceScore", data=prod_emp)
plt.title("Violinplot por Tipo de Trabajo midiendo el rendimiento")
plt.savefig("Violinplot por Tipo de Trabajo")
plt.show()

# Grafico Boxplot por Tipo de Trabajo midiendo el rendimiento
sns.boxplot(x="RemoteWork", y="PerformanceScore", data=prod_emp)
plt.title("Boxplot por Tipo de Trabajo midiendo el rendimiento")
plt.savefig("Boxplot por Tipo de Trabajo")
plt.show()

# Grafico Diagrama de violín y caja combinados midiendo Rendimiento
plt.figure()
sns.violinplot(x='RemoteWork', y='PerformanceScore', data=prod_emp, inner=None, color='skyblue')
sns.boxplot(x='RemoteWork', y='PerformanceScore', data=prod_emp, showfliers=True, width=0.2, color='white')
plt.title('Diagrama de violín y caja combinados midiendo Rendimiento')
plt.savefig("Diagrama de violín y caja combinados")
plt.show()

# Grafico Conteo de trabajadores por tipo de trabajo
sns.countplot(x="RemoteWork", data=prod_emp)
plt.title("Conteo de trabajadores remotos y presenciales")
plt.savefig("Conteo de trabajadores remotos y presenciales")
plt.show()

# Grafico de comparación trabajo remoto y no remoto por departamento, en cantidad de empleados
plt.figure(figsize=(8,4))
sns.countplot(data=prod_emp, x='Department', hue='RemoteWork')
plt.title("Comparación trabajo remoto y no remoto por departamento")
plt.ylabel("Cantidad")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("Comparación trabajo remoto y no remoto por departamento")
plt.show()

# Calculo del Error Absoluto Porcentual por Productividad
prod_remoto = prod_por_remote_work['YES']
prod_no_remoto = prod_por_remote_work['NO']
rend_remoto = rendimiento_por_tipo_trabajo['YES']
rend_no_remoto = rendimiento_por_tipo_trabajo['NO']
EAP_Prod = (abs(prod_remoto - prod_no_remoto) / prod_promedio_gral) * 100
EAP_Rend = (abs(rend_remoto - rend_no_remoto) / rendimiento_gral) * 100
print("El Error Absoluto Porcentual de Productividad entre trabajo remoto y no remoto es:", EAP_Prod.round(2), "%")
print("El Error Absoluto Porcentual de Rendimiento entre trabajo remoto y no remoto es:", EAP_Rend.round(2), "%")

# Cálculo de los estadísticos Z para productividad y rendimiento entre trabajo remoto y no remoto

# Estadístico Z para productividad
desvio_std_prod_remoto = prod_emp[prod_emp['RemoteWork'] == 'YES']['Productivity_Index'].std().round(4)
print('El valor del desvío estándar de productividad para trabajo remoto es:', desvio_std_prod_remoto)
desvio_std_prod_no_remoto =  prod_emp[prod_emp['RemoteWork'] == 'NO']['Productivity_Index'].std().round(4)
print('El valor del desvío estándar de productividad para trabajo no remoto es:', desvio_std_prod_no_remoto)
desvio_std_prod_remoto_cuadrado = (desvio_std_prod_remoto ** 2).round(4)
print('El valor del desvío estándar de productividad al cuadrado para trabajo remoto es:', desvio_std_prod_remoto_cuadrado)
desvio_std_prod_no_remoto_cuadrado = (desvio_std_prod_no_remoto ** 2).round(4)
print('El valor del desvío estándar de productividad al cuadrado para trabajo no remoto es:', desvio_std_prod_no_remoto_cuadrado)

# Calculo del estadístico Z para productividad
estadistico_z_prod = (prod_remoto - prod_no_remoto) / np.sqrt((desvio_std_prod_remoto_cuadrado / 302) + (desvio_std_prod_no_remoto_cuadrado / 198)).round(4)
print("El valor del estadístico z para productividad es:", estadistico_z_prod)

# Estadístico Z para rendimiento
desvio_std_rend_remoto = prod_emp[prod_emp['RemoteWork'] == 'YES']['PerformanceScore'].std().round(4)
print('El valor del desvío estándar de rendimiento para trabajo remoto es:', desvio_std_rend_remoto)
desvio_std_rend_no_remoto =  prod_emp[prod_emp['RemoteWork'] == 'NO']['PerformanceScore'].std().round(4)
print('El valor del desvío estándar de rendimiento para trabajo no remoto es:', desvio_std_rend_no_remoto)
desvio_std_rend_remoto_cuadrado = (desvio_std_rend_remoto ** 2).round(4)
print('El valor del desvío estándar de rendimiento al cuadrado para trabajo remoto es:', desvio_std_rend_remoto_cuadrado)
desvio_std_rend_no_remoto_cuadrado = (desvio_std_rend_no_remoto ** 2).round(4)
print('El valor del desvío estándar de rendimiento al cuadrado para trabajo no remoto es:', desvio_std_rend_no_remoto_cuadrado)

# Calculo del estadístico Z para rendimiento
estadistico_z_rend = (rend_remoto - rend_no_remoto) / np.sqrt((desvio_std_rend_remoto_cuadrado / 302) + (desvio_std_rend_no_remoto_cuadrado / 198)).round(4)
print("El valor del estadístico z para rendimiento es:", estadistico_z_rend)

# Gráfico de mapa de calor de correlaciones
plt.figure()
corr = prod_emp.select_dtypes(include=["number"]).corr()
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.title("Correlación entre variables")
plt.savefig("Mapa de correlaciones")
plt.show()

# horas trabajadas
horas_trabajadas_promedio = prod_emp['HoursPerWeek'].mean().round(2)
print("Las horas trabajadas promedio son:", horas_trabajadas_promedio)
horas_trabajadas_promedio_por_tipo_trabajo = prod_emp.groupby('RemoteWork')['HoursPerWeek'].mean().round(2)
print("La cantidad de horas trabajadas promedio por tipo de trabajo es:", horas_trabajadas_promedio_por_tipo_trabajo)
cant_horas_trabajadas = prod_emp['HoursPerWeek'].sum()
print("La cantidad total de horas trabajadas es:", cant_horas_trabajadas)
cant_horas_trabajadas_por_tipo_trabajo = prod_emp.groupby('RemoteWork')['HoursPerWeek'].sum()
print("La cantidad total de horas trabajadas por tipo de trabajo es:", cant_horas_trabajadas_por_tipo_trabajo)

#cantidad de ausencias
cant_ausencias_total = prod_emp['Absences'].sum()
print("La cantidad total de ausencias es:", cant_ausencias_total)
cant_ausencias_por_tipo_trabajo = prod_emp.groupby('RemoteWork')['Absences'].sum()
print("La cantidad total de ausencias por tipo de trabajo es:", cant_ausencias_por_tipo_trabajo)

# proyectos completados
cant_proyectos_completados_total = prod_emp['ProjectsCompleted'].sum()
print("La cantidad total de proyectos completados es:", cant_proyectos_completados_total)
cant_proyectos_completados_por_tipo_trabajo = prod_emp.groupby('RemoteWork')['ProjectsCompleted'].sum()
print("La cantidad total de proyectos completados por tipo de trabajo es:", cant_proyectos_completados_por_tipo_trabajo)    

# satisfacción
satisfaccion_promedio = prod_emp['Satisfaction'].mean().round(2)
print("La satisfacción promedio es:", satisfaccion_promedio)
satisfaccion_promedio_por_tipo_trabajo = prod_emp.groupby('RemoteWork')['Satisfaction'].mean().round(2)
print("La satisfacción promedio por tipo de trabajo es:", satisfaccion_promedio_por_tipo_trabajo)

# Grafico Pairplot para varias variables (Productivity_Index, PerformanceScore, Satisfaction, RemoteWork)
plt.figure()
sns.pairplot(prod_emp[["RemoteWork","Productivity_Index", "PerformanceScore", "Satisfaction"]], hue="RemoteWork")
plt.title("Pairplot para varias variables")
plt.savefig("Pairplot para varias variables")
plt.show()

# Grafico Pairplot para varias variables(Productivity_Index, PerformanceScore, Absences, RemoteWork)
plt.figure()
sns.pairplot(prod_emp[["RemoteWork","Productivity_Index", "PerformanceScore", "Absences"]], hue="RemoteWork")
plt.title("Pairplot para varias variables")
plt.savefig("Pairplot para varias variables")
plt.show()

# 1 Calculo de la eficiencia semanal
eficiencia = (prod_emp['ProjectsCompleted'] / prod_emp['HoursPerWeek'])
prod_emp['Eficiencia_semanal'] = eficiencia

# 1-1. redondeo los valores de la columna 'Eficiencia_semanal' a 4 decimales
prod_emp['Eficiencia_semanal'] = prod_emp['Eficiencia_semanal'].round(4)
print(prod_emp['Eficiencia_semanal'])

# 2. Índice de asistencia, redondeado a 4 decimales
prod_emp["Asistencia"] = 1 - (prod_emp["Absences"] / prod_emp["Absences"].max()).round(4)
print(prod_emp["Asistencia"])   

# 3. Normalización, con valores con 4 decimales
prod_emp["Productivity_Index_n"] = ((prod_emp["Productivity_Index"] - prod_emp["Productivity_Index"].min()) / (prod_emp["Productivity_Index"].max() - prod_emp["Productivity_Index"].min())).round(4)
prod_emp["Eficiencia_semanal_n"] = ((prod_emp["Eficiencia_semanal"] - prod_emp["Eficiencia_semanal"].min()) / (prod_emp["Eficiencia_semanal"].max() - prod_emp["Eficiencia_semanal"].min())).round(4)
prod_emp["Rendimiento_n"] = ((prod_emp["PerformanceScore"] - prod_emp["PerformanceScore"].min()) / (prod_emp["PerformanceScore"].max() - prod_emp["PerformanceScore"].min())).round(4)
prod_emp["Satisfaccion_n"] = ((prod_emp["Satisfaction"] - prod_emp["Satisfaction"].min()) / (prod_emp["Satisfaction"].max() - prod_emp["Satisfaction"].min())).round(4)
prod_emp["Asistencia_n"] = prod_emp["Asistencia"]

# 4. KPI final (personalizable)
prod_emp["KPI_IRI"] = ((
    0.02 * prod_emp["Productivity_Index_n"] +
    0.02 * prod_emp["Eficiencia_semanal_n"] +
    0.01 * prod_emp["Rendimiento_n"] +
    0.80 * prod_emp["Satisfaccion_n"] +
    0.15 * prod_emp["Asistencia_n"]
) * 100).round(4)

IRI_promedio = prod_emp['KPI_IRI'].mean().round(4)
print('El valor promedio del KPI_IRI es: ', IRI_promedio)

IRI_tipo_trabajo = prod_emp.groupby('RemoteWork')['KPI_IRI'].mean().round(4)
print("El valor del KPI_IRI por tipo de trabajo es:", IRI_tipo_trabajo)

# para cambiar el punto decimal por coma en la columna Productivity_Index en el excell
prod_emp['Productivity_Index'] = prod_emp['Productivity_Index'].astype(str)
prod_emp['Productivity_Index'] = prod_emp['Productivity_Index'].str.replace('.',',', regex=False)
print(prod_emp['Productivity_Index'])

# para cambiar el punto decimal por coma en la columna Eficiencia_semanal en el excell
prod_emp['Eficiencia_semanal'] = prod_emp['Eficiencia_semanal'].astype(str)
prod_emp['Eficiencia_semanal'] = prod_emp['Eficiencia_semanal'].str.replace('.',',', regex=False)
print(prod_emp['Eficiencia_semanal'])

# para cambiar el punto decimal por coma en la columna KPI_IRI en el excell
prod_emp['KPI_IRI'] = prod_emp['KPI_IRI'].astype(str)
prod_emp['KPI_IRI'] = prod_emp['KPI_IRI'].str.replace('.',',', regex=False)
print(prod_emp['KPI_IRI'])

# para cambiar el punto decimal por coma en la columna Productivity_Index_n en el excell
prod_emp['Productivity_Index_n'] = prod_emp['Productivity_Index_n'].astype(str)
prod_emp['Productivity_Index_n'] = prod_emp['Productivity_Index_n'].str.replace('.',',', regex=False)
print(prod_emp['Productivity_Index_n'])

# para cambiar el punto decimal por coma en la columna Eficiencia_semanal_n en el excell
prod_emp['Eficiencia_semanal_n'] = prod_emp['Eficiencia_semanal_n'].astype(str)
prod_emp['Eficiencia_semanal_n'] = prod_emp['Eficiencia_semanal_n'].str.replace('.',',', regex=False)
print(prod_emp['Eficiencia_semanal_n'])

# para cambiar el punto decimal por coma en la columna Rendimiento_n en el excell
prod_emp['Rendimiento_n'] = prod_emp['Rendimiento_n'].astype(str)   
prod_emp['Rendimiento_n'] = prod_emp['Rendimiento_n'].str.replace('.',',', regex=False)
print(prod_emp['Rendimiento_n'])

# para cambiar el punto decimal por coma en la columna Satisfaccion_n en el excell
prod_emp['Satisfaccion_n'] = prod_emp['Satisfaccion_n'].astype(str)
prod_emp['Satisfaccion_n'] = prod_emp['Satisfaccion_n'].str.replace('.',',', regex=False)
print(prod_emp['Satisfaccion_n'])

# para cambiar el punto decimal por coma en la columna Asistencia en el excell
prod_emp['Asistencia'] = prod_emp['Asistencia'].astype(str)
prod_emp['Asistencia'] = prod_emp['Asistencia'].str.replace('.',',', regex=False)
print(prod_emp['Asistencia'])

# para cambiar el punto decimal por coma en la columna Asistencia_n en el excell
prod_emp['Asistencia_n'] = prod_emp['Asistencia_n'].astype(str)
prod_emp['Asistencia_n'] = prod_emp['Asistencia_n'].str.replace('.',',', regex=False)
print(prod_emp['Asistencia_n'])

# guardo el nuevo archivo CSV con las modificaciones realizadas
prod_emp.to_csv('employee_productivity_new.csv', index=False)


