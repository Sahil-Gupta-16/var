%{
#include<stdio.h>
%}

%%

int|float|char|double|return|main|if|else|for|while { printf("Keyword : %s\n", yytext); }

[0-9]+ { printf("Number : %s\n", yytext); }

[a-zA-Z_][a-zA-Z0-9_]* { printf("Identifier : %s\n", yytext); }

[\+\-\*/=<>] { printf("Operator : %s\n", yytext); }

[\{\}\(\)\;\,] { printf("Special Symbol : %s\n", yytext); }

\"[^\"]*\" { printf("String : %s\n", yytext); }

"//".* { printf("Single line comment : %s\n", yytext); }

"/*"(.|\n)*"*/" { printf("Multi line comment detected\n"); }

[ \t\n]+ { }

. { printf("Invalid Token : %s\n", yytext); }

%%

int main() {
    printf("Enter C/C++ code (Press Ctrl+D to stop):\n\n");
    yylex();
    return 0;
}

int yywrap() {
    return 1;
}