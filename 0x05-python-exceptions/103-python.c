#include <Python.h>
#include <object.h>
#include <listobject.h>
#include <bytesobject.h>
#include <floatobject.h>

void print_python_float(PyObject *p)
{
	char *buffer = NULL;

	setbuf(stdout, NULL);
	printf("[.] float object info\n");

	if (Py_TYPE(p)->tp_name != ((PyTypeObject *)&PyFloat_Type)->tp_name &&
			strcmp(Py_TYPE(p)->tp_name, "float") != 0)
	{
		printf("  [ERROR] Invalid Float Object\n");
		return;
	}

	/* Using PyFloat_AS_DOUBLE is restricted, so we access ob_fval directly or via PyOS_double_to_string */
	/* Alternatively, Python 3.4 float structure exposes ob_fval */
	double val = ((PyFloatObject *)p)->ob_fval;

	/* Format string to match Python 3.4 float representation format */
	buffer = PyOS_double_to_string(val, 'r', 0, Py_DTSF_ADD_DOT_0, NULL);
	printf("  value: %s\n", buffer);
	PyMem_Free(buffer);
}

void print_python_bytes(PyObject *p)
{
	Py_ssize_t size = 0, i = 0;
	char *string = NULL;

	setbuf(stdout, NULL);
	printf("[.] bytes object info\n");

	if (Py_TYPE(p)->tp_name != ((PyTypeObject *)&PyBytes_Type)->tp_name &&
			strcmp(Py_TYPE(p)->tp_name, "bytes") != 0)
	{
		printf("  [ERROR] Invalid Bytes Object\n");
		return;
	}

	size = ((PyVarObject *)p)->ob_size;
	string = ((PyBytesObject *)p)->ob_sval;

	printf("  size: %ld\n", size);
	printf("  trying string: %s\n", string);


	if (size >= 10)
		printf("  first 10 bytes:");
	else
		printf("  first %ld bytes:", size + 1);

	for (i = 0; i < size && i < 10; i++)
	{
		printf(" %02x", (unsigned char)string[i]);
	}
	printf(" %02x\n", 0);
}

void print_python_list(PyObject *p)
{
	Py_ssize_t size = 0, allocated = 0, i = 0;
	PyListObject *list = (PyListObject *)p;
	const char *type_name = NULL;

	setbuf(stdout, NULL);
	printf("[*] Python list info\n");

	if (Py_TYPE(p)->tp_name != ((PyTypeObject *)&PyList_Type)->tp_name &&
			strcmp(Py_TYPE(p)->tp_name, "list") != 0)
	{
		printf("  [ERROR] Invalid List Object\n");
		return;
	}


	size = ((PyVarObject *)p)->ob_size;
	allocated = list->allocated;

	printf("[*] Size of the Python List = %ld\n", size);
	printf("[*] Allocated = %ld\n", allocated);

	for (i = 0; i < size; i++)
	{
		type_name = list->ob_item[i]->ob_type->tp_name;
		printf("Element %ld: %s\n", i, type_name);
		if (strcmp(type_name, "bytes") == 0)
		{
			print_python_bytes(list->ob_item[i]);
		}
		else if (strcmp(type_name, "float") == 0)
		{
			print_python_float(list->ob_item[i]);
		}
	}
}
