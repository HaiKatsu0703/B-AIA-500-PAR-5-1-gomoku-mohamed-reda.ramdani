##
## EPITECH PROJECT, 2022
## Gomoku
## File description:
## Makefile
##

NAME = pbrain-gomoku-ai

SRC = src/main.py

SRC_TESTS = unit_tests/test.py

NAME_UT = tests

CPY = cp

EXE = chmod a+x

RM = rm -rf

all:
	$(CPY) $(SRC) $(NAME)
	$(EXE) $(NAME)

tests_run:
	$(CPY) $(SRC_TESTS) $(NAME_UT)
	$(EXE) $(NAME_UT)
	./$(NAME_UT)

clean:
	$(RM) $(NAME)
	$(RM) $(NAME_UT)

fclean: clean

re:	fclean all

.PHONY: all clean fclean re
