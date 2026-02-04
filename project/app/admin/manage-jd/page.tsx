
// @ts-nocheck
"use client";
import { ClientController } from "@/app/controller/ClientController";
import NavAdmin from "@/app/layout/NavAdmin";
import { Button, Table } from "antd";
import Link from "next/link";
import { useEffect, useState } from "react";

export default function ManageJDPage(prop:any){
    const [data, setData] = useState([]);
    const columns = [
        { title: "Title", 
          dataIndex: "title", 
          render: (text:any, record:any) => 
          <Link href={`/admin/jd-detail?id=${record.id}`}>
            {text}
          </Link>,
         },
        { title: "Salary", dataIndex: "salary" },
    ]
    function filterJD(page:number, pageSize:number){
        new ClientController().getListJD((page - 1) * pageSize, pageSize)
        .then(res=>{
            setData(res.data)
        })
        .catch(err=>{
            console.log(err)
        })
    }
    useEffect(() => {
        filterJD(1, 10);
    }, []);
    return (
        <div>
            <NavAdmin></NavAdmin>
            <Link href="/admin/jd-detail">
                <Button type="primary" style={{margin:"10px"}}>Create New JD</Button>
            </Link>
            <div className="p-2">
                <Table 
                    columns={columns} 
                    dataSource={data} 
                    rowKey="id"
                    pagination={{
                        pageSize: 2,
                        showLessItems: false,
                        onChange: (page, pageSize) => {
                            filterJD(page, pageSize);
                        },
                    }}
                ></Table>
            </div>
        </div>
    )
}