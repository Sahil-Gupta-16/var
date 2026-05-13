%{
#include<stdio.h>
%}

%%

int|float|double|char|class|public|private|static|void|if|else|for|while|return|new { printf("Keyword : %s\n", yytext); }

[0-9]+ { printf("Number : %s\n", yytext); }

[a-zA-Z_][a-zA-Z0-9_]* { printf("Identifier : %s\n", yytext); }

[\+\-\*/=<>] { printf("Operator : %s\n", yytext); }

[\(\)\{\}\[\]\;\,\.\:] { printf("Special Symbol : %s\n", yytext); }

\"[^\"]*\" { printf("String : %s\n", yytext); }

"//".* { printf("Single Line Comment : %s\n", yytext); }

"/*"(.|\n)*"*/" { printf("Multi Line Comment\n"); }

[ \t\n]+ { }

. { printf("Invalid Token : %s\n", yytext); }

%%

int main() {
    printf("Enter Java code:\n\n");
    yylex();
    return 0;
}

int yywrap() {
    return 1;
}