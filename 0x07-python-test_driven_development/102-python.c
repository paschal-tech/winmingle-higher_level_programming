#include <Python.h>
#include <wchar.h>

/**
 *  * print_python_string - Prints information about a Python string object
 *   * @p: Pointer to a PyObject
 *    */
void print_python_string(PyObject *p)
{
	Py_ssize_t len;
	wchar_t *wide_str;

	printf("[.] string object info\n");
	if (p == NULL || !PyUnicode_Check(p))
	{
		printf("  [ERROR] Invalid String Object\n");
		return;
	}

	if (PyUnicode_IS_COMPACT_ASCII(p))
		printf("  type: compact ascii\n");
	else
		printf("  type: compact unicode object\n");

	len = PyUnicode_GET_LENGTH(p);
	printf("  length: %zd\n", len);

	wide_str = PyUnicode_AsWideCharString(p, NULL);
	if (wide_str != NULL)
	{
		wprintf(L"  value: %ls\n", wide_str);
		PyMem_Free(wide_str);
	}
}
