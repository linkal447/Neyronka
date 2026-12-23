// Уровни скобок.cpp : This file contains the 'main' function. Program execution begins and ends there.
//

#include <iostream>
#include <fstream>

char GetConvertChar(char ch, int Level)
{
	if (ch == '(')
		switch (Level % 3)
		{
		case 0: return '(';
		case 1: return '[';
		case 2: return '{';
		}
	else if(ch== ')')
		switch (Level % 3)
		{
		case 0: return ')';
		case 1: return ']';
		case 2: return '}';
		}

	return ch;
}

int main(int argc, char* argv[])
{
	if (argc != 3)
	{
		std::cout << "error";
		return 1;
	}

	std::ifstream in(argv[1]);
	if (!in) {
		std::cout << "Не удалось открыть файл\n";
		return 2;
	}

	std::ofstream out(argv[2]);
	if (!in) {
		std::cout << "Не удалось открыть файл\n";
		return 3;
	}

	int Level = 0;
	char ch;
	while (in.get(ch)) {
		if (ch == '(')
		{
			ch = GetConvertChar(ch,Level);
			Level++;
		}
		else if (ch == ')')
		{
			Level--;
			ch = GetConvertChar(ch, Level);
		}
		out << ch;
	}

	return 0;
}
