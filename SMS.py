{\rtf1\ansi\ansicpg1252\cocoartf2822
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fnil\fcharset0 Menlo-Regular;}
{\colortbl;\red255\green255\blue255;\red183\green111\blue179;\red15\green16\blue16;\red173\green176\blue178;
\red67\green192\blue160;\red120\green129\blue140;\red198\green146\blue255;\red253\green149\blue70;\red202\green202\blue202;
\red150\green204\blue255;\red189\green198\blue208;\red167\green197\blue152;\red70\green137\blue204;\red212\green214\blue154;
}
{\*\expandedcolortbl;;\cssrgb\c77255\c52549\c75294;\cssrgb\c7059\c7451\c7843;\cssrgb\c73333\c74510\c74902;
\cssrgb\c30588\c78824\c69020;\cssrgb\c54510\c58039\c61961;\cssrgb\c82353\c65882\c100000;\cssrgb\c100000\c65098\c34118;\cssrgb\c83137\c83137\c83137;
\cssrgb\c64706\c83922\c100000;\cssrgb\c78824\c81961\c85098;\cssrgb\c70980\c80784\c65882;\cssrgb\c33725\c61176\c83922;\cssrgb\c86275\c86275\c66667;
}
\paperw11900\paperh16840\margl1440\margr1440\vieww11520\viewh8400\viewkind0
\deftab720
\pard\pardeftab720\partightenfactor0

\f0\fs24 \cf2 \cb3 \expnd0\expndtw0\kerning0
\outl0\strokewidth0 \strokec2 import\cf4 \strokec4  \cf5 \strokec5 streamlit\cf4 \strokec4  \cf2 \strokec2 as\cf4 \strokec4  \cf5 \strokec5 st\cf4 \cb1 \strokec4 \
\cf2 \cb3 \strokec2 import\cf4 \strokec4  \cf5 \strokec5 pandas\cf4 \strokec4  \cf2 \strokec2 as\cf4 \strokec4  \cf5 \strokec5 pd\cf4 \cb1 \strokec4 \
\
\pard\pardeftab720\partightenfactor0
\cf6 \cb3 \strokec6 # Page configuration\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 st\cf4 \strokec4 .\cf7 \strokec7 set_page_config\cf4 \strokec4 (\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf8 \strokec8 page_title\cf9 \strokec9 =\cf10 \strokec10 "Student Management Portal"\cf4 \strokec4 ,\cb1 \
\cb3     \cf8 \strokec8 page_icon\cf9 \strokec9 =\cf10 \strokec10 "\uc0\u55356 \u57323 "\cf4 \strokec4 ,\cb1 \
\cb3     \cf8 \strokec8 layout\cf9 \strokec9 =\cf10 \strokec10 "wide"\cf4 \cb1 \strokec4 \
\cb3 )\cb1 \
\
\pard\pardeftab720\partightenfactor0
\cf6 \cb3 \strokec6 # Application heading\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 st\cf4 \strokec4 .\cf11 \strokec11 title\cf4 \strokec4 (\cf10 \strokec10 "\uc0\u55356 \u57323  Student Management Portal"\cf4 \strokec4 )\cb1 \
\cf5 \cb3 \strokec5 st\cf4 \strokec4 .\cf11 \strokec11 subheader\cf4 \strokec4 (\cf10 \strokec10 "DPS International School"\cf4 \strokec4 )\cb1 \
\cf5 \cb3 \strokec5 st\cf4 \strokec4 .\cf11 \strokec11 write\cf4 \strokec4 (\cf10 \strokec10 "Welcome to the Student Information System"\cf4 \strokec4 )\cb1 \
\
\pard\pardeftab720\partightenfactor0
\cf6 \cb3 \strokec6 # Hardcoded student data\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf11 \cb3 \strokec11 students\cf4 \strokec4  \cf9 \strokec9 =\cf4 \strokec4  [\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \{\cb1 \
\cb3         \cf10 \strokec10 "ID"\cf4 \strokec4 : \cf12 \strokec12 101\cf4 \strokec4 ,\cb1 \
\cb3         \cf10 \strokec10 "Name"\cf4 \strokec4 : \cf10 \strokec10 "Rahul"\cf4 \strokec4 ,\cb1 \
\cb3         \cf10 \strokec10 "Class"\cf4 \strokec4 : \cf10 \strokec10 "8"\cf4 \strokec4 ,\cb1 \
\cb3         \cf10 \strokec10 "Duration"\cf4 \strokec4 : \cf10 \strokec10 "2 Years"\cf4 \strokec4 ,\cb1 \
\cb3         \cf10 \strokec10 "School Name"\cf4 \strokec4 : \cf10 \strokec10 "DPS Internationalsa School"\cf4 \cb1 \strokec4 \
\cb3     \},\cb1 \
\cb3     \{\cb1 \
\cb3         \cf10 \strokec10 "ID"\cf4 \strokec4 : \cf12 \strokec12 102\cf4 \strokec4 ,\cb1 \
\cb3         \cf10 \strokec10 "Name"\cf4 \strokec4 : \cf10 \strokec10 "Priya"\cf4 \strokec4 ,\cb1 \
\cb3         \cf10 \strokec10 "Class"\cf4 \strokec4 : \cf10 \strokec10 "9"\cf4 \strokec4 ,\cb1 \
\cb3         \cf10 \strokec10 "Duration"\cf4 \strokec4 : \cf10 \strokec10 "3 Years"\cf4 \strokec4 ,\cb1 \
\cb3         \cf10 \strokec10 "School Name"\cf4 \strokec4 : \cf10 \strokec10 "Public School"\cf4 \cb1 \strokec4 \
\cb3     \},\cb1 \
\cb3     \{\cb1 \
\cb3         \cf10 \strokec10 "ID"\cf4 \strokec4 : \cf12 \strokec12 103\cf4 \strokec4 ,\cb1 \
\cb3         \cf10 \strokec10 "Name"\cf4 \strokec4 : \cf10 \strokec10 "Amit"\cf4 \strokec4 ,\cb1 \
\cb3         \cf10 \strokec10 "Class"\cf4 \strokec4 : \cf10 \strokec10 "7"\cf4 \strokec4 ,\cb1 \
\cb3         \cf10 \strokec10 "Duration"\cf4 \strokec4 : \cf10 \strokec10 "1 Year"\cf4 \strokec4 ,\cb1 \
\cb3         \cf10 \strokec10 "School Name"\cf4 \strokec4 : \cf10 \strokec10 "ABC Public School"\cf4 \cb1 \strokec4 \
\cb3     \},\cb1 \
\cb3     \{\cb1 \
\cb3         \cf10 \strokec10 "ID"\cf4 \strokec4 : \cf12 \strokec12 104\cf4 \strokec4 ,\cb1 \
\cb3         \cf10 \strokec10 "Name"\cf4 \strokec4 : \cf10 \strokec10 "Sneha"\cf4 \strokec4 ,\cb1 \
\cb3         \cf10 \strokec10 "Class"\cf4 \strokec4 : \cf10 \strokec10 "10"\cf4 \strokec4 ,\cb1 \
\cb3         \cf10 \strokec10 "Duration"\cf4 \strokec4 : \cf10 \strokec10 "4 Years"\cf4 \strokec4 ,\cb1 \
\cb3         \cf10 \strokec10 "School Name"\cf4 \strokec4 : \cf10 \strokec10 "ABC Public School"\cf4 \cb1 \strokec4 \
\cb3     \},\cb1 \
\cb3     \{\cb1 \
\cb3         \cf10 \strokec10 "ID"\cf4 \strokec4 : \cf12 \strokec12 105\cf4 \strokec4 ,\cb1 \
\cb3         \cf10 \strokec10 "Name"\cf4 \strokec4 : \cf10 \strokec10 "Rohan"\cf4 \strokec4 ,\cb1 \
\cb3         \cf10 \strokec10 "Class"\cf4 \strokec4 : \cf10 \strokec10 "8"\cf4 \strokec4 ,\cb1 \
\cb3         \cf10 \strokec10 "Duration"\cf4 \strokec4 : \cf10 \strokec10 "2 Years"\cf4 \strokec4 ,\cb1 \
\cb3         \cf10 \strokec10 "School Name"\cf4 \strokec4 : \cf10 \strokec10 "ABC Public School"\cf4 \cb1 \strokec4 \
\cb3     \}\cb1 \
\cb3 ]\cb1 \
\
\pard\pardeftab720\partightenfactor0
\cf6 \cb3 \strokec6 # Convert list into DataFrame\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf11 \cb3 \strokec11 df\cf4 \strokec4  \cf9 \strokec9 =\cf4 \strokec4  \cf5 \strokec5 pd\cf4 \strokec4 .\cf5 \strokec5 DataFrame\cf4 \strokec4 (\cf11 \strokec11 students\cf4 \strokec4 )\cb1 \
\
\pard\pardeftab720\partightenfactor0
\cf6 \cb3 \strokec6 # Display total student count\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 st\cf4 \strokec4 .\cf11 \strokec11 metric\cf4 \strokec4 (\cf10 \strokec10 "Total Students"\cf4 \strokec4 , \cf7 \strokec7 len\cf4 \strokec4 (\cf11 \strokec11 students\cf4 \strokec4 ))\cb1 \
\
\pard\pardeftab720\partightenfactor0
\cf6 \cb3 \strokec6 # Display student records\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 st\cf4 \strokec4 .\cf11 \strokec11 header\cf4 \strokec4 (\cf10 \strokec10 "Student Details"\cf4 \strokec4 )\cb1 \
\cf5 \cb3 \strokec5 st\cf4 \strokec4 .\cf11 \strokec11 dataframe\cf4 \strokec4 (\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf11 \strokec11 df\cf4 \strokec4 ,\cb1 \
\cb3     \cf8 \strokec8 use_container_width\cf9 \strokec9 =\cf13 \strokec13 True\cf4 \strokec4 ,\cb1 \
\cb3     \cf8 \strokec8 hide_index\cf9 \strokec9 =\cf13 \strokec13 True\cf4 \cb1 \strokec4 \
\cb3 )\cb1 \
\
\pard\pardeftab720\partightenfactor0
\cf6 \cb3 \strokec6 # Search student\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 st\cf4 \strokec4 .\cf11 \strokec11 header\cf4 \strokec4 (\cf10 \strokec10 "Search Student"\cf4 \strokec4 )\cb1 \
\
\pard\pardeftab720\partightenfactor0
\cf11 \cb3 \strokec11 student_id\cf4 \strokec4  \cf9 \strokec9 =\cf4 \strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf11 \strokec11 number_input\cf4 \strokec4 (\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf10 \strokec10 "Enter Student ID"\cf4 \strokec4 ,\cb1 \
\cb3     \cf8 \strokec8 min_value\cf9 \strokec9 =\cf12 \strokec12 0\cf4 \strokec4 ,\cb1 \
\cb3     \cf8 \strokec8 step\cf9 \strokec9 =\cf12 \strokec12 1\cf4 \cb1 \strokec4 \
\cb3 )\cb1 \
\
\pard\pardeftab720\partightenfactor0
\cf2 \cb3 \strokec2 if\cf4 \strokec4  \cf5 \strokec5 st\cf4 \strokec4 .\cf11 \strokec11 button\cf4 \strokec4 (\cf10 \strokec10 "Search"\cf4 \strokec4 ):\cb1 \
\pard\pardeftab720\partightenfactor0
\cf4 \cb3     \cf11 \strokec11 result\cf4 \strokec4  \cf9 \strokec9 =\cf4 \strokec4  \cf11 \strokec11 df\cf4 \strokec4 [\cf11 \strokec11 df\cf4 \strokec4 [\cf10 \strokec10 "ID"\cf4 \strokec4 ] \cf14 \strokec14 ==\cf4 \strokec4  \cf11 \strokec11 student_id\cf4 \strokec4 ]\cb1 \
\
\cb3     \cf2 \strokec2 if\cf4 \strokec4  \cf13 \strokec13 not\cf4 \strokec4  \cf11 \strokec11 result\cf4 \strokec4 .\cf11 \strokec11 empty\cf4 \strokec4 :\cb1 \
\cb3         \cf5 \strokec5 st\cf4 \strokec4 .\cf11 \strokec11 success\cf4 \strokec4 (\cf10 \strokec10 "Student Found!"\cf4 \strokec4 )\cb1 \
\cb3         \cf5 \strokec5 st\cf4 \strokec4 .\cf11 \strokec11 dataframe\cf4 \strokec4 (\cf11 \strokec11 result\cf4 \strokec4 , \cf8 \strokec8 hide_index\cf9 \strokec9 =\cf13 \strokec13 True\cf4 \strokec4 )\cb1 \
\cb3     \cf2 \strokec2 else\cf4 \strokec4 :\cb1 \
\cb3         \cf5 \strokec5 st\cf4 \strokec4 .\cf11 \strokec11 error\cf4 \strokec4 (\cf10 \strokec10 "Student not found!"\cf4 \strokec4 )\cb1 \
\
\pard\pardeftab720\partightenfactor0
\cf6 \cb3 \strokec6 # Footer\cf4 \cb1 \strokec4 \
\pard\pardeftab720\partightenfactor0
\cf5 \cb3 \strokec5 st\cf4 \strokec4 .\cf11 \strokec11 divider\cf4 \strokec4 ()\cb1 \
\cf5 \cb3 \strokec5 st\cf4 \strokec4 .\cf11 \strokec11 caption\cf4 \strokec4 (\cf10 \strokec10 "ABC Public School | Student Management System"\cf4 \strokec4 )\cb1 \
}