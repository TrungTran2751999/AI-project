// @ts-nocheck
"use client";
import { Table } from "antd";
import NavAdmin from "../layout/NavAdmin";
import Link from "next/link";
import { useEffect, useState } from "react";
import { ClientController } from "../controller/ClientController";

export default function Admin(){
    const [data, setData] = useState([]);
    const columns = [
        { title: "Title", 
          dataIndex: "title", 
          render: (text:any, record:any) => 
          <Link href={`/admin/jd-detail?id=${record.id_jd}`}>
            {text}
          </Link>,
         },
        { title: "CV", dataIndex: "cv" },
        { title: "Tech stack match", dataIndex: "tech_stack_match",
            render: (text:any, record:any) => 
                <div dangerouslySetInnerHTML={{ __html: text }} />
            },
        { title: "Tech stack miss", dataIndex: "missing_tech_stack" ,
            render: (text:any, record:any) => 
                <div dangerouslySetInnerHTML={{ __html: text }} />
        },
    ]
    function filterJD(){
        new ClientController().getListCV()
        .then(res=>{
            setData(res.data)
        })
        .catch(err=>{
            console.log(err)
        })
    }
    useEffect(() => {
        filterJD();
    }, []);
    return (
        <div>
            <NavAdmin></NavAdmin>
            <div className="p-2">
                <div className="p-2">
                <Table 
                    columns={columns} 
                    dataSource={data} 
                    rowKey="id"
                    pagination={{
                        pageSize: 2,
                        showLessItems: false,
                    }}
                ></Table>
            </div>
            </div>
        </div>
    )
}