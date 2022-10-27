drop database if exists Jankun;
create database Jankun;
use Jankun;

create table User(
    uuid UUID primary key not null default UUID(),
    name text unique not null,
    email text unique not null,
    discord_id text unique,
    archived boolean not null default false
);

create table Job(
    uuid UUID primary key not null default UUID(),
    name text unique not null,
    template text not null,
    archived boolean not null default false
);
